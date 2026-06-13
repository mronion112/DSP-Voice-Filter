#include<stdio.h>
#include<sndfile.h>
#include<stdlib.h>
#include<fftw3.h>
#include<math.h>
// libsndfile và FFTW, PortAudio, GNUPlot


int main(){

    SNDFILE *file;
    SF_INFO info;
    info.format = 0;


    file = sf_open("Guitar.wav", SFM_READ, &info);
    //                          SFM_WRITE
    //                          SFM_RDWR 

    float *buffer = malloc(info.frames * info.channels * sizeof(float));

    sf_readf_float(file, buffer, info.frames);

    sf_close(file);

    printf("Frames : %d\n", info.frames);
    printf("Samplerate : %d\n", info.samplerate);
    printf("Seconds : %d\n", info.frames / info.samplerate);
    printf("Buffer : %d", *buffer);


    int N = 1024;

    fftw_complex *in = fftw_malloc(sizeof(fftw_complex) * N);
    fftw_complex *out = fftw_malloc(sizeof(fftw_complex) * N );

    fftw_plan p = fftw_plan_dft_1d(N, in, out,
                                FFTW_FORWARD,
                                FFTW_ESTIMATE);

    
    for(int i = 0; i < N; i++){
        // in[i][0] = sin(2*3.14*440* i / 44100);
        in[i][0] = buffer[i];
        in[i][1] = 0;
    }
    

    fftw_execute(p);

    double mag[N];

    for(int i = 0; i < N; i++){
        mag[i] = sqrt(out[i][0]*out[i][0] +
                    out[i][1]*out[i][1]);
    }

    FILE *f = fopen("spectrum.txt", "w");

    for(int i = 0; i < N/2; i++){
        double freq = (double)i * 44100.0 / N;
        double mag = sqrt(out[i][0]*out[i][0] + out[i][1]*out[i][1]);

        fprintf(f, "%f %f\n", freq, mag);
    }

    FILE *f1 = fopen("waveform.txt", "w");

    for(int i = 0; i < N; i++){
        double t = (double)i / 44100.0; // thời gian (giây)
        fprintf(f1, "%f %f\n", t, buffer[i * info.channels]);
    }

    fclose(f1);

    fclose(f);

    fftw_destroy_plan(p);
    fftw_free(in);
    fftw_free(out);
    

    


    

}