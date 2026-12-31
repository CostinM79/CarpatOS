ARG BAZA=quay.io/fedora/fedora-kinoite:45
FROM scratch AS ctx
COPY build_files /build_files
COPY system_files /system_files
COPY actualizare /actualizare

FROM ${BAZA}
RUN --mount=type=bind,from=ctx,source=/,target=/ctx \
    --mount=type=tmpfs,dst=/tmp \
    bash /ctx/build_files/build.sh
RUN bootc container lint
LABEL org.opencontainers.image.title="CarpatOS"
LABEL containers.bootc=1
