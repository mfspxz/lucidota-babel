//! BABEL engine — continuous adversarial representation testing.
//!
//! Contract (BABEL-VERIFY §5): the general metamorphic relation
//! R(G, T(G), F(G), F(T(G))) (Chen et al. 2018, Def. 1). The
//! round-trip equation T^-1(F(T(G))) = F(G) is the invariance
//! special case, used for the reversible transforms only, and the
//! decode is legitimate only because every conclusion type in this
//! slice is representation-bearing. Lossy transforms instantiate R
//! as a bounded-residual predicate; mutations as an appropriateness
//! predicate.
//!
//! Usage: babel run [--manifest manifest.txt] [--batch NAME]

mod checker;
mod graph;
mod rng;
mod runner;
mod sha256;
mod subjects;
mod transforms;

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() < 2 || args[1] != "run" {
        eprintln!("usage: babel run [--manifest PATH] [--batch NAME]");
        std::process::exit(2);
    }
    let mut manifest = "manifest.txt".to_string();
    let mut batch: Option<String> = None;
    let mut i = 2;
    while i < args.len() {
        match args[i].as_str() {
            "--manifest" => {
                manifest = args[i + 1].clone();
                i += 2;
            }
            "--batch" => {
                batch = Some(args[i + 1].clone());
                i += 2;
            }
            other => {
                eprintln!("unknown arg {}", other);
                std::process::exit(2);
            }
        }
    }
    std::process::exit(runner::run(&manifest, batch));
}
