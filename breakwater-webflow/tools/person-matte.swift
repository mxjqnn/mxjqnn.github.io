// Person matte (Vision, accurate) saved as a grey PNG the size of the photo: seg.swift <outdir> <files...>
import Foundation
import Vision
import AppKit
import CoreImage
let out = CommandLine.arguments[1]
let ctx = CIContext()
for path in CommandLine.arguments.dropFirst(2) {
    guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil), let cg = CGImageSourceCreateImageAtIndex(src, 0, nil) else { print("ERR", path); continue }
    let req = VNGeneratePersonSegmentationRequest(); req.qualityLevel = .accurate; req.outputPixelFormat = kCVPixelFormatType_OneComponent8
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    guard let pb = req.results?.first?.pixelBuffer else { print("NOMASK", path); continue }
    var ci = CIImage(cvPixelBuffer: pb)
    ci = ci.transformed(by: CGAffineTransform(scaleX: CGFloat(cg.width) / ci.extent.width, y: CGFloat(cg.height) / ci.extent.height))
    let name = ((path as NSString).lastPathComponent as NSString).deletingPathExtension
    let url = URL(fileURLWithPath: out + "/" + name + ".png")
    try? ctx.writePNGRepresentation(of: ci, to: url, format: .L8, colorSpace: CGColorSpace(name: CGColorSpace.linearGray)!)
    print("ok", name, cg.width, cg.height)
}
