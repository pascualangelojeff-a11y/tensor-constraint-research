"""Educational 64-bit toy-SPN diffusion comparison; not a secure cipher.

Compares identity wiring, the PRESENT 64-bit bit permutation, and an
illustrative neighbour-XOR layer. Reports mean Hamming distance after
flipping each input bit of one fixed state.
"""
SBOX = (12, 5, 6, 11, 9, 0, 10, 13, 3, 14, 15, 8, 4, 7, 1, 2)


def substitute(x):
 y = 0
    for i in range(16):
 y |= SBOX[(x >> (4 * i)) & 15]
    return y


def present_permute(x):
 y = 0
    for i in range(64):
 j = (16 * i) % 63 if i != 63 else 63
 y |= ((x >> i) & 1)
    return y


def xor_mix(x):
 y = 0
    for i in range(16):
 a = (x >> (4 * i)) & 15
 b = (x >> (4 * ((i + 1) % 16))) & 15
 y |= (a ^ (((b >> 1) | (b &lt;&lt; 3)) &amp; 15)) &lt;&lt; (4 * i)
    return y


def profile(layer, rounds=5):
 base = 0x0123456789ABCDEF
 variants = [base ^ (1 &lt;&lt; i) for i in range(64)]
 result = []
    for _ in range(rounds):
 base = layer(substitute(base))
 variants = [layer(substitute(v)) for v in variants]
 result.append(sum((v ^ base).bit_count() for v in variants) / 64)
    return result


if __name__ == "__main__":
 layers = {
        "identity wiring": lambda x: x,
        "PRESENT permutation": present_permute,
        "toy XOR mixer": xor_mix,
    }
    print("Mean changed output bits after one input-bit flip (64-bit state)")
    for ame, layer in layers.items():
        print( ame, [round(v, 2) for v in profile(layer)])
    print("About 32/64 is a random-mapping avalanche reference, not a security proof.")
    print("This is not the full PRESENT cipher and is not suitable for encryption.")
