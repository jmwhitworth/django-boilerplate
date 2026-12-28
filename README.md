# django-boilerplate

This is a template repository for starting new django projects the way I like it.

## Packages

- uv as package manager
- Vite & `django-vite` for assets
- Tailwind v4
- `whitenoise`
- `django-tasks-db`
- `django-storages` for S3-compatible media storage
- In local/development:
    - `django-debug-toolbar`
    - `django-zeal` for N+1 detection

## Features

Includes a `common` app which has some base models/utils derived from HackSoftware's [Django-Styleguide](https://github.com/HackSoftware/Django-Styleguide).

Includes a `users` app which overrides the default `User` model. It add no extra functionality out of the gate, but having it in place in a project from day 1 ensures that there's no complications in the future in the common situation where you need to add fields to the user model.

Includes Dockerfile and compose files for containerisation. It's tailored towards deploying to Docker Swarm via Dokploy, but can be easily modified.

## Deploying

Both environments run on Dokploy.

| Environment | Compose file               | Deploys                                   |
| ----------- | -------------------------- | ----------------------------------------- |
| Staging     | `docker-compose.yml`       | Builds from source on each push to `main` |
| Production  | `docker-compose-swarm.yml` | Runs a released image on Docker Swarm     |

Production needs `IMAGE_NAME`, `VERSION` and `SITE_DOMAIN` set alongside the app's own variables (see `.env.sample`). To deploy a release, set `VERSION` to its number without the `v` and redeploy.

New containers start and migrate while the old ones are still serving, so migrations need to work with the previous release's code.

Only the web service rolls back automatically when a release fails its healthcheck. Set `VERSION` back and redeploy so the worker matches it.

Custom error pages, `noindex` headers outside production, and canonical and Open Graph tags are included. Set `SITE_NAME`, `SITE_TAGLINE` and `OG_IMAGE`, and replace `public/favicon.svg`.

## Media

Media is stored in `MEDIA_ROOT` unless `MEDIA_BUCKET_NAME` is set. Django only serves local media when `DEBUG` is on and the compose file has no volumes, so deployed projects with uploads need a bucket.

## Prettifying

There's 3 packages for making things pretty:

- djhtml (Django prettifying)
- prettier
- rustywind

These can be ran individually, but there's also a `prettify.sh` bash script to make it a bit easier.

## Releasing

Bump the version with `bump-my-version`:

```sh
uv run bump-my-version bump patch  # or minor / major
```

This updates `pyproject.toml`, `uv.lock`, `package.json` and `package-lock.json`. It doesn't commit or tag. Once the bump is committed and pushed, publishing a GitHub release tagged `vX.Y.Z` builds the container image. The build fails if the tag doesn't match the version in `pyproject.toml`.

## Starting a new project

Replace `django-boilerplate` in `pyproject.toml`, `uv.lock`, `package.json`, `package-lock.json` and `.env.sample`, and `django_boilerplate` in the service names in `docker-compose-swarm.yml`. The service names need to be unique on the shared `dokploy-network`.
