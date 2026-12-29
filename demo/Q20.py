"""Practical 20: Small Bayesian Network - Burglary, Earthquake, Alarm."""

P_B = 0.001
P_E = 0.002
# P(Alarm=True | burglary, earthquake)
P_A = {(True, True): 0.95, (True, False): 0.94,
       (False, True): 0.29, (False, False): 0.001}
# P(JohnCalls=True | Alarm), P(MaryCalls=True | Alarm)
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}

def joint_probability(b, e, a, j, m):
    pb = P_B if b else 1-P_B
    pe = P_E if e else 1-P_E
    pa = P_A[(b, e)] if a else 1-P_A[(b, e)]
    pj = P_J[a] if j else 1-P_J[a]
    pm = P_M[a] if m else 1-P_M[a]
    return pb * pe * pa * pj * pm

def main():
    total = joint_probability(True, False, True, True, True)
    # Posterior P(Burglary | John calls, Mary calls), by enumeration.
    numerator = denominator = 0.0
    for b in (False, True):
        for e in (False, True):
            for a in (False, True):
                p = joint_probability(b, e, a, True, True)
                denominator += p
                if b: numerator += p
    print("Bayesian Network: Burglary -> Alarm <- Earthquake -> Calls")
    print(f"Example joint P(B=true,E=false,A=true,J=true,M=true) = {total:.8f}")
    print(f"Posterior P(Burglary | JohnCalls, MaryCalls) = {numerator/denominator:.4%}")
if __name__ == "__main__":
    main()
