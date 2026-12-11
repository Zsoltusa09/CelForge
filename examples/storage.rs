use std::{collections::BTreeMap, hint::black_box, time::Instant};
fn main() {
    // Same deterministic writes and reads. This is a layout probe, not editor or model latency.
    let coords: Vec<_> = (0..100_000u32)
        .map(|i| {
            let v = i.wrapping_mul(2654435761);
            (
                (v % 64) as usize + 192,
                ((v >> 15) % 64) as usize + 192,
                (v >> 24) as u8,
            )
        })
        .collect();
    let mut dense = vec![0u8; 512 * 512];
    let mut tiles = BTreeMap::<(usize, usize), [u8; 256]>::new();
    let start = Instant::now();
    for &(x, y, c) in black_box(&coords) {
        dense[y * 512 + x] = c
    }
    black_box(&dense);
    let dense_ns = start.elapsed().as_nanos();
    let start = Instant::now();
    for &(x, y, c) in black_box(&coords) {
        tiles.entry((x / 16, y / 16)).or_insert([0; 256])[(y % 16) * 16 + x % 16] = c
    }
    black_box(&tiles);
    let tile_ns = start.elapsed().as_nanos();
    for y in 0..512 {
        for x in 0..512 {
            assert_eq!(
                dense[y * 512 + x],
                tiles
                    .get(&(x / 16, y / 16))
                    .map_or(0, |t| t[(y % 16) * 16 + x % 16])
            )
        }
    }
    println!("{{\"scene\":512,\"writes\":{},\"dense_ns\":{},\"tile_ns\":{},\"dense_payload\":{},\"tile_payload_excluding_map\":{}}}",coords.len(),dense_ns,tile_ns,dense.len(),tiles.len()*256);
}
