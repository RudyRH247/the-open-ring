# Weighted cache with pinned entries

## Procedure
Start with an empty cache of capacity 7. Process requests in ascending request order.
If the requested key is already present, count one hit, make that key the most recently used, retain its existing size, and replace its pinned status with the current request's pin value.
If the requested key is absent, it is a miss. Evict entries only if needed to make room for this entry, choosing each time the least recently used unpinned entry. If evicting every unpinned entry still would not make enough room, reject the request without evicting anything.
Otherwise evict unpinned entries as needed and insert the requested key as the most recently used entry, with the size and pin value of this request. Count each removed entry as one eviction. A pin value of 1 means pinned; 0 means unpinned.
Report final cache order from least recently used to most recently used.
