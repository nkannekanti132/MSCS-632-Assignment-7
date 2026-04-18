let data = [4; 7; 2; 9; 1; 5; 7; 3; 7; 2; 8; 2; 6]

let calculate_mean lst =
  let sum = List.fold_left ( + ) 0 lst in
  float_of_int sum /. float_of_int (List.length lst)

let calculate_median lst =
  let sorted = List.sort compare lst in
  let n = List.length sorted in
  if n mod 2 = 1 then
    float_of_int (List.nth sorted (n / 2))
  else
    let mid1 = List.nth sorted (n / 2 - 1) in
    let mid2 = List.nth sorted (n / 2) in
    float_of_int (mid1 + mid2) /. 2.0

let calculate_mode lst =
  let freq_table =
    List.fold_left
      (fun acc x ->
        let count =
          match List.assoc_opt x acc with
          | Some c -> c
          | None -> 0
        in
        let filtered = List.filter (fun (k, _) -> k <> x) acc in
        (x, count + 1) :: filtered)
      [] lst
  in
  let max_count =
    List.fold_left (fun acc (_, c) -> max acc c) 0 freq_table
  in
  let modes =
    List.filter (fun (_, c) -> c = max_count) freq_table
    |> List.map fst
    |> List.sort compare
  in
  (modes, max_count)

let print_list lst =
  print_string "[";
  let rec aux = function
    | [] -> ()
    | [x] -> print_int x
    | x :: rest ->
      print_int x;
      print_string "; ";
      aux rest
  in
  aux lst;
  print_string "]"

let () =
  Printf.printf "==========================================\n";
  Printf.printf "  Statistics Calculator (OCaml - Functional)\n";
  Printf.printf "==========================================\n\n";

  print_string "Input: ";
  print_list data;
  Printf.printf "\nNumber of elements: %d\n\n" (List.length data);

  Printf.printf "--- Results ---\n";
  Printf.printf "Mean:   %.2f\n" (calculate_mean data);
  Printf.printf "Median: %.2f\n" (calculate_median data);

  let (modes, count) = calculate_mode data in
  print_string "Mode:   ";
  let rec print_modes = function
    | [] -> ()
    | [x] -> print_int x
    | x :: rest ->
      print_int x;
      print_string ", ";
      print_modes rest
  in
  print_modes modes;
  Printf.printf " (appeared %d time(s))\n" count;

  Printf.printf "\n==========================================\n"
