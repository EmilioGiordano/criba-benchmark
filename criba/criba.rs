use std::env;

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() != 2 {
        eprintln!("uso: {} N", args[0]);
        std::process::exit(1);
    }
    let n: usize = args[1].parse().expect("N debe ser un número");
    if n < 2 { println!("0"); return; }

    let mut is_prime = vec![true; n + 1];
    is_prime[0] = false;
    is_prime[1] = false;

    let mut i = 2usize;
    while i * i <= n {
        if is_prime[i] {
            let mut j = i * i;
            while j <= n {
                is_prime[j] = false;
                j += i;
            }
        }
        i += 1;
    }

    let count = is_prime.iter().filter(|&&p| p).count();
    println!("{}", count);
}

