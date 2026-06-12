## 2024-05-24 - Optimize Nuxt Data Hydration via useFetch Transform
**Learning:** Using `pick` in Nuxt's `useFetch` strips out array data when the API returns an array or paginated object (e.g. `{ results: [...] }`).
**Action:** Instead of `pick`, use the `transform` property to map over the results array to extract specific fields. This successfully reduces the size of the `__NUXT_DATA__` hydration payload for list endpoints.
