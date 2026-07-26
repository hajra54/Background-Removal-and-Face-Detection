
# Hajra Shafiq  bcpe223017


# Minimalist Modern Image Processor

A powerful and user-friendly image processing application built with Python and Tkinter. This tool provides multiple image processing features including background removal, face detection, and various editing capabilities.

## Features

### 🎨 Image Processing
- **Background Removal** - Automatically remove image backgrounds
- **Foreground Extraction** - Extract and display only the foreground
- **Foreground Inverted** - Inverted colors of the foreground
- **Background B/W** - Convert background to black and white
- **Face Detection** - Automatically detect and highlight faces with red rectangles

### ✏️ Image Editing
- **Crop Image** - Select area with mouse drag and crop
- **Add Text** - Add draggable text to images
- **Invert Colors** - Invert all colors in the image
- **Undo Changes** - Revert last edit (crop, text, or invert)
- **Save Image** - Export processed images as PNG files

### 🖱️ Interactive Features
- **Mouse-based Crop Selection** - Click and drag to select crop area
- **Draggable Text** - Move text anywhere on the image before saving
- **Real-time Coordinate Display** - See x, y coordinates while hovering
- **Horizontal Scrolling** - View all processed versions side by side

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Required Libraries
Install all dependencies using pip:

```bash
pip install rembg opencv-python numpy pillow
```

### Individual Package Installation
```bash
pip install rembg          # Background removal
pip install opencv-python  # Image processing and face detection
pip install numpy          # Array operations
pip install pillow         # Image manipulation
```

## Usage

### Running the Application
```bash
python image_processor.py
```

### Step-by-Step Guide

1. **Upload Image**
   - Click "Upload Image" button
   - Select an image file (JPG, JPEG, or PNG)
   - Wait for processing to complete

2. **View Processed Images**
   - Six versions will be displayed automatically:
     - Original
     - Background Removed
     - Foreground
     - Foreground Inverted
     - Background B/W
     - Face Detection

3. **Crop an Image**
   - Click "Crop" button on any processed image
   - Click and drag on the image to select area
   - Coordinates will auto-fill (x1, y1, x2, y2)
   - Click "Crop Image" to apply
   - Use "Undo" to revert if needed

4. **Add Text**
   - Click "Text" button on any processed image
   - Enter your text in the dialog
   - Click and drag the text to desired position
   - Click "Save Text" to apply
   - Use "Undo" to revert if needed

5. **Invert Colors**
   - Click "Invert" button to invert all colors
   - Use "Undo" to revert

6. **Save Image**
   - Click "Save" button on any processed image
   - Choose location and filename
   - Image will be saved as PNG

7. **Reset**
   - Click "Reset" button to reprocess the original image
   - This clears all edits and undo history

## Interface Guide

### Main Window
- **Top Bar**: Upload and Reset buttons
- **Image Cards**: Each processed version in a white card
- **Bottom Scroll**: Horizontal scrollbar to navigate all images

### Crop Window
- **Image Display**: Shows full-size image
- **Coordinate Display**: Real-time x, y position of mouse
- **Input Fields**: 
  - x1 (left): Left edge position
  - y1 (top): Top edge position
  - x2 (right): Right edge position
  - y2 (bottom): Bottom edge position
- **Mouse Selection**: Click and drag to auto-fill coordinates

### Text Window
- **Image Display**: Shows image with text overlay
- **Draggable Text**: Click and drag to reposition
- **Save Button**: Apply text to image

## Technical Details

### Image Processing Pipeline
1. Original image loaded with OpenCV
2. Background removal using rembg AI model
3. Foreground extraction using alpha masking
4. Color inversion with numpy operations
5. Face detection using Haar Cascade classifier
6. Image resizing for optimal display (max 250px)

### File Formats
- **Input**: JPG, JPEG, PNG
- **Output**: PNG (preserves transparency)

### Performance
- Processing time depends on image size
- Background removal is AI-based and may take 2-5 seconds
- Face detection is real-time
- All other operations are instant

## Troubleshooting

### Common Issues

**Problem**: Background removal is slow
- **Solution**: Use smaller images or wait for processing to complete

**Problem**: Face detection not working
- **Solution**: Ensure faces are clearly visible and front-facing

**Problem**: Crop coordinates not working
- **Solution**: Use mouse selection instead of manual entry, or verify coordinates are within image bounds

**Problem**: Text appears too small
- **Solution**: Currently uses default font size (this can be customized in code)

**Problem**: Undo button not working
- **Solution**: Undo only works after making an edit (crop, text, or invert)

## Keyboard Shortcuts
Currently no keyboard shortcuts are implemented. All actions are button-based.

## Limitations
- Text size is fixed (default font)
- Only one text can be added at a time (subsequent texts replace previous)
- Face detection works best with front-facing faces
- Background removal quality depends on image complexity

## Future Enhancements
Potential features for future versions:
- Custom font size and color selection
- Multiple text layers
- Additional filters and effects
- Batch processing
- Rotation and flip tools
- Brightness/contrast adjustment

## License
This project is open source and available for personal and educational use.

## Credits
- **rembg**: AI-powered background removal
- **OpenCV**: Computer vision and face detection
- **Pillow**: Image manipulation
- **Tkinter**: GUI framework

## Support
For issues or questions, please check:
1. All required packages are installed correctly
2. Python version is 3.7 or higher
3. Image files are in supported formats

---
