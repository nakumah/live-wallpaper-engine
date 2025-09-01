import numpy as np

def sinusoidal_perturbations(
    X0: np.ndarray,
    t: float,
    waves: list,
    audio_amp: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Apply one or more sinusoidal waves to 3D particle positions.

    Parameters
    ----------
    X0 : (N, 3) float array
        Rest positions of particles.
    t : float
        Time in seconds.
    waves : list of dict
        Each dict can have:
          - 'A': float or (3,) array, amplitude magnitude (or per-axis).
          - 'k': (3,) array, wave vector (direction * spatial frequency).
          - 'omega': float, angular frequency (rad/s).
          - 'phi': float, phase offset (rad).
          - 'dir': (3,) array, displacement direction (unit). If None, uses longitudinal (along k̂).
            For transverse motion, pass a unit vector orthogonal to k.
        Example:
          {'A': 0.2, 'k': [0.0, 0.0, 2*np.pi/5], 'omega': 6.0, 'phi': 0.0, 'dir': [0,1,0]}
    audio_amp : float
        Optional external modulation (e.g., from audio level).

    Returns
    -------
    X : (N, 3) array
        Displaced positions X = X0 + sum_i A_i * sin(k_i·X0 - ω_i t + φ_i) * dir_i
    V : (N, 3) array
        Velocities from time derivative of the displacement field:
        V = sum_i (-A_i ω_i) * cos(phase) * dir_i
    """
    X0 = np.asarray(X0, dtype=np.float64)
    N = X0.shape[0]
    disp = np.zeros_like(X0)
    vel  = np.zeros_like(X0)

    for w in waves:
        A = np.asarray(w.get('A', 0.1), dtype=np.float64)        # scalar or (3,)
        k = np.asarray(w.get('k', [0, 0, 2*np.pi/10]), float)     # (3,)
        omega = float(w.get('omega', 4.0))
        phi = float(w.get('phi', 0.0))
        dir_vec = w.get('dir', None)

        # unit wave direction k̂ and default displacement direction
        k_norm = np.linalg.norm(k) + 1e-12
        khat = k / k_norm
        if dir_vec is None:
            d = khat                           # longitudinal (along k̂)
        else:
            d = np.asarray(dir_vec, float)
            d_norm = np.linalg.norm(d) + 1e-12
            d = d / d_norm                     # ensure unit length

        # phase for each particle: θ = k·x - ω t + φ
        theta = (X0 @ k) - omega * t + phi

        # amplitude can be scalar or per-axis
        if np.ndim(A) == 0:
            A_dir = (audio_amp * A) * d       # (3,)
        else:
            A_dir = audio_amp * np.asarray(A) # (3,) per-axis amplitude; ignore d

        # displacement and velocity contributions
        s = np.sin(theta)                      # (N,)
        c = np.cos(theta)                      # (N,)

        if np.ndim(A) == 0:
            disp += s[:, None] * A_dir[None, :]
            vel  += (-omega) * c[:, None] * A_dir[None, :]
        else:
            # per-axis amplitude, ignore 'dir'
            disp += s[:, None] * A_dir[None, :]
            vel  += (-omega) * c[:, None] * A_dir[None, :]

    X = X0 + disp
    return X, vel



def radial_sinusoidal_perturbations(X0, t, waves, origin=np.array([0,0,0]),
                                    noise_amp=0.0, noise_scale=1.0, noise_speed=1.0, seed=None):
    """
    Apply sinusoidal perturbations and evolving noise that radiate from a point `origin`.

    Parameters
    ----------
    X0 : ndarray, shape (N,3)
        Initial particle positions
    t : float
        Time variable
    waves : list of dict
        Each wave is {"A": amplitude, "k": None, "omega": frequency, "phi": phase}
        Here k is ignored; the distance from origin is used.
    origin : array-like, shape (3,)
        The point from which the perturbations radiate
    noise_amp : float
        Maximum amplitude of noise
    noise_scale : float
        Spatial frequency of noise
    noise_speed : float
        Temporal evolution speed of noise
    seed : int or None
        Random seed
    """
    rng = np.random.default_rng(seed)

    X = X0.copy()
    V = np.zeros_like(X0)

    # Compute vector from origin and distance
    r_vec = X0 - origin
    r = np.linalg.norm(r_vec, axis=1) + 1e-12  # avoid div by zero

    for w in waves:
        A = w.get("A", 0.1)
        omega = w.get("omega", 1.0)
        phi = w.get("phi", 0.0)
        # radial phase = distance from origin minus omega*t
        theta = r - omega*t + phi
        # displacement along radial direction (unit vector)
        disp = (A * np.sin(theta))[:, None] * (r_vec / r[:, None])
        vel  = (-A * omega * np.cos(theta))[:, None] * (r_vec / r[:, None])
        X += disp
        V += vel

    # Radial evolving noise
    if noise_amp > 0.0:
        # structured noise based on distance from origin
        spatial = noise_scale * r + noise_speed * t
        noise = noise_amp * np.sin(spatial)[:, None] * (r_vec / r[:, None])
        X += noise
        V += noise_amp * noise_speed * np.cos(spatial)[:, None] * (r_vec / r[:, None])

    return X, V

def radial_decay_waves(X0, t, waves, origin=np.array([0,0,0]), decay=0.2, mode="exp"):
    """
    Radial sinusoidal perturbations from an origin with decay.

    Parameters
    ----------
    X0 : ndarray, shape (N,3)
        Initial particle positions
    t : float
        Time variable
    waves : list of dict
        Each wave is {"A": amplitude, "omega": frequency, "phi": phase}
    origin : array-like, shape (3,)
        Center point where waves radiate from
    decay : float
        Decay rate
    mode : str, "exp" or "inv"
        Type of amplitude decay with distance
    """
    X = X0.copy()
    V = np.zeros_like(X0)

    # Compute vector from origin and distance
    r_vec = X0 - origin
    r = np.linalg.norm(r_vec, axis=1) + 1e-12  # avoid div by zero
    r_hat = r_vec / r[:, None]  # radial unit vectors

    for w in waves:
        A0 = w.get("A", 0.1)
        omega = w.get("omega", 1.0)
        phi = w.get("phi", 0.0)

        # Amplitude decays with distance
        if mode == "exp":
            A = A0 * np.exp(-decay * r)
        elif mode == "inv":
            A = A0 / (1 + decay * r)
        else:
            raise ValueError("mode must be 'exp' or 'inv'")

        # radial phase
        theta = r - omega * t + phi

        # displacement and velocity along radial direction
        disp = (A * np.sin(theta))[:, None] * r_hat
        vel  = (-A * omega * np.cos(theta))[:, None] * r_hat

        X += disp
        V += vel

    return X, V