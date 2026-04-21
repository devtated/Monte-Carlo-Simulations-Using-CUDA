#include <stdio.h>
#include <curand_kernel.h>
#include <stdlib.h>

__global__ void monteCarlo(
    float *paths,
    float S0,
    float mu,
    float sigma,
    int N_PATHS,
    int N_STEPS,
    float DT,
    int seed
) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;

    if (idx >= N_PATHS) return;

    curandState state;
    curand_init(seed, idx, 0, &state);

    float S = S0;

    for (int t = 0; t < N_STEPS; t++) {
        float Z = curand_normal(&state);
        S = S * exp((mu - 0.5f * sigma * sigma) * DT + sigma * sqrt(DT) * Z);
        paths[idx * N_STEPS + t] = S;
    }
}

int main(int argc, char *argv[]) {

    if (argc < 7) {
        printf("Usage:\n");
        printf("monte_carlo S0 mu sigma N_PATHS N_STEPS THREADS\n");
        return 1;
    }

    float S0 = atof(argv[1]);
    float mu = atof(argv[2]);
    float sigma = atof(argv[3]);

    int N_PATHS = atoi(argv[4]);
    int N_STEPS = atoi(argv[5]);
    int THREADS = atoi(argv[6]);

    float DT = 1.0f / 252.0f;

    float *d_paths, *h_paths;

    int size = N_PATHS * N_STEPS * sizeof(float);

    h_paths = (float*)malloc(size);
    cudaMalloc(&d_paths, size);

    int blocks = (N_PATHS + THREADS - 1) / THREADS;

    monteCarlo<<<blocks, THREADS>>>(
        d_paths, S0, mu, sigma,
        N_PATHS, N_STEPS, DT, 42
    );

    cudaMemcpy(h_paths, d_paths, size, cudaMemcpyDeviceToHost);

    FILE *fp = fopen("output_simulation.csv", "w");

    for (int i = 0; i < N_PATHS; i++) {
        for (int t = 0; t < N_STEPS; t++) {
            fprintf(fp, "%f", h_paths[i * N_STEPS + t]);
            if (t != N_STEPS - 1) fprintf(fp, ",");
        }
        fprintf(fp, "\n");
    }

    fclose(fp);

    cudaFree(d_paths);
    free(h_paths);

    printf("Simulation complete\n");
    return 0;
}