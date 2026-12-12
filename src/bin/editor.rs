use celforge::{output, History, Project};
use font8x8::{UnicodeFonts, BASIC_FONTS};
use minifb::{Key, KeyRepeat, MouseButton, MouseMode, Window, WindowOptions};
use serde_json::json;
use std::{path::PathBuf, time::Instant};
const W: usize = 800;
const TOP: usize = 48;
const BUTTONS: [(&str, Key); 10] = [
    ("Pencil", Key::P),
    ("Eraser", Key::E),
    ("Fill", Key::F),
    ("Layer", Key::Tab),
    ("Onion", Key::N),
    ("Undo", Key::Z),
    ("Redo", Key::Y),
    ("Play", Key::Space),
    ("Save", Key::S),
    ("Export", Key::X),
];
fn label(buf: &mut [u32], x: usize, y: usize, text: &str, color: u32) {
    for (i, c) in text.chars().enumerate() {
        if let Some(g) = BASIC_FONTS.get(c) {
            for (j, &row) in g.iter().enumerate() {
                for k in 0..8 {
                    let xx = x + 8 * i + k;
                    if xx < W && y + j < H && row & (1 << k) != 0 {
                        buf[(y + j) * W + xx] = color
                    }
                }
            }
        }
    }
}
const H: usize = 560;
fn main() -> Result<(), String> {
    let path = PathBuf::from(
        std::env::args()
            .nth(1)
            .ok_or("usage: cel-editor PROJECT.cel [--smoke]")?,
    );
    let mut p = Project::load(&path)?;
    let mut disk = p.rev;
    let mut hist = History::default();
    let mut win =
        Window::new("Cel.Forge", W, H, WindowOptions::default()).map_err(|e| e.to_string())?;
    win.set_target_fps(60);
    let (mut fi, mut li, mut col) = (0, 0, 1usize.min(p.state.palette.len() - 1));
    let mut zoom = ((H - TOP - 92) / p.state.h).clamp(1, 16) as i32;
    let (mut pan_x, mut pan_y) = (0, 0);
    let (mut playing, mut onion, mut fill) = (false, false, false);
    let mut start = Instant::now();
    let mut buf = vec![0; W * H];
    let mut prev = None;
    let mut status = String::new();
    let mut previous_down = false;
    while win.is_open() && !win.is_key_down(Key::Escape) {
        let mut keys = win.get_keys_pressed(KeyRepeat::No);
        let down = win.get_mouse_down(MouseButton::Left);
        if down && !previous_down {
            if let Some((x, y)) = win.get_mouse_pos(MouseMode::Discard) {
                if (20.0..TOP as f32).contains(&y) {
                    keys.push(BUTTONS[(x as usize * BUTTONS.len() / W).min(BUTTONS.len() - 1)].1)
                }
            }
        }
        previous_down = down;
        for key in keys {
            match key {
                Key::I => {
                    status = match p.state.diagnostics() {
                        Ok(r) => format!("{} warnings  {}", r["total"], r["warnings"][0]),
                        Err(e) => e,
                    };
                }
                Key::S => match p.save(&path, Some(disk)) {
                    Ok(()) => {
                        disk = p.rev;
                        status = "saved".into()
                    }
                    Err(e) => status = e,
                },
                Key::O => match Project::load(&path) {
                    Ok(next) => {
                        p = next;
                        disk = p.rev;
                        hist = History::default();
                        fi = 0;
                        li = 0;
                        col = 0
                    }
                    Err(e) => status = e,
                },
                Key::X => {
                    status = output::export(&p.state, &path)
                        .err()
                        .unwrap_or("exported".into())
                }
                Key::Z | Key::Y => {
                    status = p
                        .history(key == Key::Z, &mut hist)
                        .err()
                        .unwrap_or_default()
                }
                Key::Space => {
                    playing = !playing;
                    start = Instant::now()
                }
                Key::N => onion = !onion,
                Key::F => fill = !fill,
                Key::E => {
                    col = 0;
                    fill = false
                }
                Key::P => {
                    fill = false;
                    col = col.max(1).min(p.state.palette.len() - 1)
                }
                Key::Tab => li = (li + 1) % p.state.layers.len(),
                Key::Right => {
                    playing = false;
                    fi = (fi + 1) % p.state.frames.len()
                }
                Key::Left => {
                    playing = false;
                    fi = (fi + p.state.frames.len() - 1) % p.state.frames.len()
                }
                Key::Equal => zoom = (zoom + 1).min(32),
                Key::Minus => zoom = (zoom - 1).max(1),
                Key::A => pan_x -= zoom,
                Key::D => pan_x += zoom,
                Key::W => pan_y -= zoom,
                Key::Down => pan_y += zoom,
                _ => (),
            }
        }
        if playing {
            fi = p.state.seek(start.elapsed().as_millis())
        }
        let s = &p.state;
        let sw = s.w;
        let sh = s.h;
        let ox = (W as i32 - sw as i32 * zoom) / 2 + pan_x;
        let oy = TOP as i32 + ((H - TOP - 72) as i32 - sh as i32 * zoom) / 2 + pan_y;
        let mut dot = None;
        if let Some((mx, my)) = win.get_mouse_pos(MouseMode::Discard) {
            let (mx, my) = (mx as i32, my as i32);
            let down = win.get_mouse_down(MouseButton::Left);
            let erase = win.get_mouse_down(MouseButton::Right);
            if down && my >= H as i32 - 32 {
                fi = (mx as usize * s.frames.len() / W).min(s.frames.len() - 1);
                playing = false
            } else if down && my >= H as i32 - 64 {
                col = (mx as usize * s.palette.len() / W).min(s.palette.len() - 1)
            } else if (down || erase)
                && !playing
                && my >= TOP as i32
                && my < (H - 64) as i32
                && mx >= ox
                && my >= oy
            {
                let (x, y) = ((mx - ox) / zoom, (my - oy) / zoom);
                if x < sw as i32 && y < sh as i32 {
                    dot = Some((x, y));
                    if prev != dot {
                        let color = if erase { 0 } else { col };
                        let op = if fill {
                            json!(["fill", x, y, color])
                        } else if let Some((px, py)) = prev {
                            json!(["line", px, py, x, y, color])
                        } else {
                            json!(["pixel", x, y, color])
                        };
                        let tx = json!({"doc":s.id,"base":p.rev,"target":{"frame":s.frames[fi].id,"layer":s.layers[li].id},"ops":[op]});
                        status = p.apply(&tx, &mut hist).err().unwrap_or_default()
                    }
                }
            }
        }
        prev = dot;
        let s = &p.state;
        let pixels = s.render(&s.frames[fi].id);
        let ghost =
            onion.then(|| s.render(&s.frames[(fi + s.frames.len() - 1) % s.frames.len()].id));
        for (y, row) in buf.chunks_exact_mut(W).enumerate() {
            for (x, d) in row.iter_mut().enumerate() {
                let rgb = if y < 20 {
                    0x151f26
                } else if y < TOP {
                    let n = x * BUTTONS.len() / W;
                    let active = match BUTTONS[n].1 {
                        Key::P => !fill && col > 0,
                        Key::F => fill,
                        Key::E => !fill && col == 0,
                        Key::N => onion,
                        Key::Space => playing,
                        _ => false,
                    };
                    if x % (W / BUTTONS.len()) < 1 {
                        0x182729
                    } else if active {
                        0x34615b
                    } else {
                        0x303942
                    }
                } else if y >= H - 32 {
                    let i = x * s.frames.len() / W;
                    if x == 0 || i != (x - 1) * s.frames.len() / W {
                        0x151920
                    } else if i == fi {
                        0xe7b951
                    } else {
                        0x496469
                    }
                } else if y >= H - 64 {
                    let i = x * s.palette.len() / W;
                    let c = s.palette[i];
                    if i == col && y < H - 60 {
                        0xffffff
                    } else {
                        (c[0] as u32) << 16 | (c[1] as u32) << 8 | c[2] as u32
                    }
                } else if x as i32 >= ox
                    && y as i32 >= oy
                    && (x as i32 - ox) / zoom < sw as i32
                    && (y as i32 - oy) / zoom < sh as i32
                {
                    let xx = (x as i32 - ox) / zoom;
                    let yy = (y as i32 - oy) / zoom;
                    let i = (yy as usize * sw + xx as usize) * 4;
                    let mut bg = if (xx / 4 + yy / 4) % 2 == 0 { 72 } else { 83 };
                    if ghost.as_ref().is_some_and(|g| g[i + 3] > 0) {
                        bg = 122
                    }
                    let a = pixels[i + 3] as u32;
                    let ch = |j: usize| (pixels[i + j] as u32 * a + bg * (255 - a) + 127) / 255;
                    ch(0) << 16 | ch(1) << 8 | ch(2)
                } else {
                    0x262b35
                };
                *d = rgb
            }
        }
        label(
            &mut buf,
            9,
            6,
            &format!(
                "{}  /  {}  /  {}x{}  /  {}x",
                s.id, s.layers[li].id, sw, sh, zoom
            ),
            0xb9d2c8,
        );
        for (i, (name, key)) in BUTTONS.iter().enumerate() {
            label(
                &mut buf,
                i * W / BUTTONS.len() + 9,
                30,
                if *key == Key::Space && playing {
                    "Pause"
                } else {
                    name
                },
                0xf3efe1,
            );
        }
        let cell = W / s.frames.len();
        if cell >= 56 {
            for (i, f) in s.frames.iter().enumerate() {
                label(
                    &mut buf,
                    i * W / s.frames.len() + 4,
                    H - 25,
                    &f.id.chars().take((cell - 8) / 8).collect::<String>(),
                    if i == fi { 0x202727 } else { 0xf4eedc },
                );
                label(
                    &mut buf,
                    i * W / s.frames.len() + 4,
                    H - 12,
                    &format!("{} ms", f.ms),
                    if i == fi { 0x202727 } else { 0xcbded2 },
                );
            }
        }
        win.set_title(&format!(
            "Cel.Forge | {} | {} / {} | {} {} | {} | Space play · Tab layer · S save · X export",
            s.id,
            s.frames[fi].id,
            s.layers[li].id,
            if fill { "fill" } else { "pencil" },
            col,
            status
        ));
        win.update_with_buffer(&buf, W, H)
            .map_err(|e| e.to_string())?;
        if std::env::args().any(|a| a == "--smoke") {
            break;
        }
    }
    Ok(())
}
