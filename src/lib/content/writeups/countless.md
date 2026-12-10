A chip to read handwritten numbers input as a black-and-white 8x8 image incredibly fast, using a custom model.

## Inspiration

I was inspired to make an ASIC write after I designed [darshg321/Icey](https://github.com/darshg321/Icey), a beginner's FPGA board. From this board, I learned Verilog and understood the power of lower level hardware. After designing an FPGA board, I didn't really have anywhere else to go further into hardware than ASIC either. So when Kai announced #asic in Hack Club, I was pretty happy. This chip specifically was inspired by how I wanted to learn how AI models work, but since this chip is way too small for real multiplicative weights, I settled on adders. I also wanted to create a series for #dayoneof, but since I was also running it, I didn't end up having time to make more than a few videos (but the one I did got 20k views!) Through this board, I learned how models work roughly!

## Making it

Unlike what you'd expect, this ASIC project starts not from Verilog, but instead from Python. To create my custom model, I took scikit-learn's handwritten numbers dataset. Since this was my first time writing code by hand in quite a while, it was an adjustment to remember the syntax from when I last wrote python by hand, all the way in grade 9.

We start in weights.py, where for every digit in the dataset, since the numbers are originally in grayscale with many values between pure black and white it could be, we must first convert it into black and white. What I landed on for the threshold of treating a gray pixel as black is 6, though this is an arbitrary value, it just happened to produce the most accuracy later on.

```python src/weights.py#L5
THRESHOLD_BLACK = 6
```

<div class="old">

This is done to every digit image in the dataset. Now that we have a good black and white matrix, we can figure out how many times a pixel is black (filled), or white (empty). We create an empty 8x8 matrix for each digit, and loop through every image, where if a pixel is filled in it gets 1 added to that position in the matrix.

```python src/weights.py#L13-L14
if pixel > THRESHOLD_BLACK:
    filled[i][j] += 1
```

Since we know how many total images there are for each digit, by dividing the count of filled by the number of total images, we get a percentage that represents how often that pixel is filled for a digit. Now, with some cutoffs, we can assign a positive (+1) or negative (-1) weight to each pixel position for each digit. Through trial and error, I landed on a cutoff of 50% for positive and 5% for negative, meaning if a pixel is filled in more than 50% of the time it gets a positive weight, and if it's filled is less than 5% of the time it gets a negative weight.

```python src/weights.py#L3-L4
CUTOFF_POS = 0.5
CUTOFF_NEG = 0.05
```

</div>

Now, we have a weight for each digit, so we must check the accuracy of our model. In accuracy.py, we take each weight and check through the same scikit-learn dataset (ideally we should use fresh data for more accurate real-world numbers, but this is a very simple model.) We take each image and loop through each pixel, comparing to the weights of each digit. If the weight is +1 and the pixel is filled in, the score for that digit is increased. Similarly, if the weight is -1 and the pixel is empty, the score is increased.

```python src/accuracy.py#L12-L13
if black and dig_weight[i][j] == 1 or not black and dig_weight[i][j] == -1:
    score += 1
```

However, if they're not the same, the score is decreased. From this, we now have a score for each digit on how closely it matches our weights. We can now simply take the highest score, and that's our digit!

```python src/accuracy.py#L41
guess = dig_scores.index(max(dig_scores))
```

## Verilog

Implementing this in Verilog was tricky, but not actually as bad as I thought it'd be (maybe because I had the Python already figured out?) Firstly, another Python script was used, to output the weights as a Verilog module that I could use in my main project.v.

```python src/generate_verilog.py#L36-L37
pos = f"    assign pos{i} = 64'b{to_binary(digit, 1)};"
neg = f"    assign neg{i} = 64'b{to_binary(digit, -1)};"
```

### Input

I initialize an array of 64, and every cycle, 8 new bits (pixels) of the image load into the chip, top down, utilizing all 8 inputs for maximum speed.

```verilog src/project.v#L17-L19
always @(posedge clk) begin  // every clock cycle
  if (!rst_n) img <= 64'b0;  // fill with zeroes
  else img <= {img[55:0], ui_in};  // new img is top 56 px, then 8 new from in
```

### Processing

Verilog has this neat function that's actually simpler than Python for comparisons, where I can just create a mask, and use `(img & pos)`, where pos is the positive weights, and using a little helper `count()` function, i can quickly get the score of each digit.

<div class="old">

```verilog src/project.v#L62-L63
score = $signed({1'b0, count((img & pos) | (~img & neg))}) -
    $signed({1'b0, count((~img & pos) | (img & neg))});
```

Unfortunately, finding the highest score and second highest score is still annoying. Since scores can be negative numbers, it works out not very nicely, in using weird signed annoyances.

```verilog src/project.v#L80
reg signed [7:0] best, second;
```

</div>

Other than that though, it's about the same as any other programming language with a high that gets continually updated in a for loop.

```verilog src/project.v#L90-L91
for (i = 0; i < 10; i = i + 1)
if (scores[i] > best) begin
```

### Output

Since a digit can be 0-9, it requires 4 bits, and with 8 dedicated outputs, 4 are bits for the highest scoring digit, and 4 are for the second highest scoring digit.

```verilog src/project.v#L103
assign uo_out[7:0]  = {second_dig, best_dig};
```

<div class="old">

The 8 bi-directional pins are also used to output confidence, which is highest score - second highest score.

```verilog src/project.v#L104
assign uio_out[7:0] = best - second;
```

</div>

## Simulation

{{waveform}}

## Hardware

{{fpga-online}}

{{icey}}

## Layout

{{layout}}

<div class="old">

## Next steps

There are quite a lot of optimizations that could have been made to the chip, such as apparently a certain Verilog trick exists to halve the amount of space used, and by adding a constant to scores I can get rid of the signed/unsigned scuff. I'm sure I could also improve the accuracy of the model itself with some constant additions, but overall, I'm pretty happy with this project. I can't wait to get the chip!

</div>

## Update 12/10/26

So I got lied to for the deadline, and ended up having another day, so I spent a long time adding the optimizations I put in next steps.

### Weights

In Python, using my adder system, I swapped to scikit-learn's LogisticRegression, which brought my accuracy up to 88% with weights.

### New pinout

I then moved onto Verilog optimizations. The first thing I did, was cap confidence output at 15, which is fine because realistically there's not really any scenario where the difference between the first and second digit's score is over 15. This allowed me express confidence in only 4 bits, which consequently gave me more bits of bidirectional pins to use. The first thing I added with my newly-aquired bits was a VALID bit, which allows anything using the chip to actually know which result is valid without precisely timing the start of the chip, since while rows are getting loaded in for each image, there's only one "frame" per 8 "frames" which have a full 8x8 digit image loaded, and so has valid scoring. Next, I got space for a start bit, which similarly makes the chip easier to use by just telling the chip to treat the row as the first one. I also created a debug mode for the chip, which simply lets me check the score of each digit when running an image. Lastly, I added a 7-seg display mode, after realizing since the TinyTapeout carrier boards have one, it's the perfect use case for a demo.

### Efficiencies

The signed wackiness I was talking about earlier in the writeup was fixed by simply adding 64 to scores, which meant it was never negative, and so I could stop adding extra bits everywhere for a sign. I also used the constant optimization trick. My previous statement to get the scores using the image and weights was to give +1 for similaries in positive and negative, and -1 for differences. This works out to, however, the same as 2 * similarities + differences + (positive weights + negative weights). The second half of this statement is a constant, and so gets reduced, halving the amount of adders I need.

Overall, lots of changes that hopefully pay off in the real chip!

