/* Same relative gate storage as Humboldt, with extra pages for User32
   and GDI32 bindings and private handle slots below the name buffer. */
SECTIONS {
  . = 0x1000;
  .text : { *(.text) }
  CELL0 = 0x5000;
  RUNNING = 0x5008;
  PAGECODE = 0x500c;
  STD = 0x5010;
  GOT = 0x5030;
  MORE = 0x5040;
  SCRATCH = 0x5080;
  HG_SLOTS = 0x5c00;
  WITHIN = 0x5ff0;
  FUNCTIONS = 0x5ff8;
  NAME = 0x6000;
  LINE = 0x8000;
  WIDE = 0x12000;
  . = 0x25000;
  .imports : { *(.imports) }
}
