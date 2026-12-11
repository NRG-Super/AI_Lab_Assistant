# Chapter 8 — Virtual Memory

Virtual memory gives each process its own address space. Page tables map
virtual pages to physical memory. If a needed page is absent from RAM,
the operating system handles a page fault and may load the page from disk.

Key concepts: virtual addresses, page tables, demand paging, page faults.