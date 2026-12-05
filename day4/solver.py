# charges based on instruction (barcode is made up of instrs)
# goal is to minimize the len of instructions
# so must be at least the len of unique chars
with open("input.txt") as f:
  patterns = ["".join(f.read().splitlines())]
  total = 0
  for p in patterns:
    u = set(p)
    if "?" in u:
      u.remove("?")
    min_len = len(u)
    if min_len < 2:
      total += 1
      continue
    check_len = min_len
    while check_len < len(p):
      bank = ["?" for _ in range(check_len)]
      i = 0
      while i < len(p):
        pp, bb = p[i], bank[i%check_len]
        if bb == '?' and pp != '?':
          bank[i%check_len] = pp
        elif bb != '?' and pp != '?' and bb != pp:
          break
        i+=1
      else:
        total += check_len
        break
      check_len+=1
    else:
      total += len(p)
  print(total)
