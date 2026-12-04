# Measure area with Fiji

Fiji includes ImageJ tools for measuring objects in images. Calibration converts pixel measurements into physical units. A segmentation decision determines which pixels enter an object.

## Figure 46 · Two objects with a known ground truth

![Two objects with a known ground truth](figures/46-preview.png)

**Caption** · The squares contain 400 and 900 pixels. A linear scale of 0.5 µm per pixel gives 0.25 µm² per pixel.

## Create two squares in Fiji

Open Plugins → New → Macro. Paste these lines and click Run.

```ijm
newImage("Squares", "8-bit black", 96, 64, 1);
setColor(195);
makeRectangle(8, 23, 20, 20); run("Fill");
makeRectangle(50, 17, 30, 30); run("Fill");
run("Select None");
```

## Measure their areas

1. Under Analyze → Set Scale, enter 2 pixels for a known distance of 1 µm. Keep the pixel aspect ratio at 1.
2. Under Image → Adjust → Threshold, select 100 through 255 and apply the mask. The squares are the foreground objects.
3. Enable Area under Analyze → Set Measurements. Run Analyze → Analyze Particles with size 0–Infinity and Display Results. Compare the two results with the caption.

## Check your understanding

What areas should appear in the results? What would a value four times too large suggest?

### Answer

Expect 100 and 225 µm², in either order. Values of 400 and 900 are the areas in square pixels. Recheck the scale, the reported units and the dimensions of the selected objects.

## Course reading

- [ImageJ · Set Scale, Measure and Analyze Particles](https://imagej.net/ij/docs/menus/analyze.html)
- [ImageJ · Macro functions](https://imagej.net/ij/developer/macro/functions.html)
