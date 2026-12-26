# How the charts are made

The three charts in the README are runs of Eris, not drawings. To make them again:

1. Copy `readme_data.rs` into `crates/foreplay-eris/examples/` of [Foreplay](https://github.com/xirtus/foreplay).
2. In Foreplay, with `$OUT` as this folder:

```sh
cargo run --release -p foreplay-eris --example readme_data -- days 7 21 > $OUT/days.csv
cargo run --release -p foreplay-eris --example readme_data -- years 1   > $OUT/years.csv
cargo run --release -p foreplay-eris --example readme_data -- water 7   > $OUT/water.csv
```

3. Here: `python3 draw.py`

The same seed gives the same lives, so the charts only change when Eris does.
