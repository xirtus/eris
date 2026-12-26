//! Numbers behind the charts of the Eris README: a few days of some people, and years of a country.
use foreplay_eris::living::{World, land::PlaceKind, life::*};

fn main() {
    let what = std::env::args().nth(1).unwrap_or_default();
    let seed = std::env::args().nth(2).map_or(7, |a| a.parse().unwrap());
    if what == "days" {
        let from: u32 = std::env::args().nth(3).map_or(21, |a| a.parse().unwrap());
        let mut w = World::small(seed);
        w.advance(from * DAY);
        println!("name,minute,hunger,tired,lonely,cents,act,job,home");
        for _ in 0..3 * DAY / (10 * MINUTE) {
            w.advance(10 * MINUTE);
            for id in 0..w.beings.len() as Id {
                if !w.is_person(id) || !w.beings[id as usize].alive {
                    continue;
                }
                w.feel(id);
                let (b, p) = (&w.beings[id as usize], w.who(id));
                let act = if b.trip.is_some() { "Going".into() } else { format!("{:?}", b.act) };
                println!(
                    "{},{},{:.3},{:.3},{:.3},{},{},{},{}",
                    b.name, w.now / MINUTE, b.hunger, b.tired, p.lonely, p.money,
                    act.split('(').next().unwrap(), p.job.is_some(), p.home.is_some()
                );
            }
        }
    } else if what == "water" {
        // Who is at the water, and who is in the bar, by the hour of the day.
        let mut w = World::small(seed);
        let days = 96;
        let mut at = std::collections::BTreeMap::<String, [u32; 24]>::new();
        for _ in 0..days * DAY / (10 * MINUTE) {
            w.advance(10 * MINUTE);
            let h = hour(w.now) as usize % 24;
            for b in w.beings.iter().filter(|b| b.alive && b.trip.is_none()) {
                let who = match (b.soul, w.kind(b.at)) {
                    (Soul::Animal(s), PlaceKind::Waterhole) => s.nature().name,
                    (Soul::Person(_), PlaceKind::Bar) if b.act != Act::Work => "bar",
                    (Soul::Person(_), PlaceKind::Waterhole) => "person",
                    _ => continue,
                };
                at.entry(who.into()).or_default()[h] += 1;
            }
        }
        for (who, n) in at {
            println!("{who},{}", n.map(|n| format!("{:.3}", n as f32 / 6.0 / days as f32)).join(","));
        }
    } else {
        let mut w = World::small(seed);
        println!("day,season,price,days_of_food,deer,rabbit,owl,mice,fish,people");
        for _ in 0..192 {
            w.advance(DAY);
            let m = &w.markets[0];
            let sum = |f: fn(&foreplay_eris::living::nature::Small) -> f32| {
                w.land.places.iter().map(|p| f(&p.small)).sum::<f32>()
            };
            println!(
                "{},{},{:.3},{:.2},{},{},{},{:.0},{:.0},{}",
                w.now / DAY, w.season().name(), m.price, m.food / m.eaten,
                w.count(0, Species::Deer), w.count(0, Species::Rabbit), w.count(0, Species::Owl),
                sum(|s| s.mice), sum(|s| s.fish),
                (0..w.beings.len() as Id).filter(|&i| w.is_person(i) && w.beings[i as usize].alive).count()
            );
        }
    }
}
