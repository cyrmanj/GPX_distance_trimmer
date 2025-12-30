#!/usr/bin/env python3

import argparse
import sys
import os

import gpxpy
from geopy.distance import geodesic


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Trim a GPX track by distance (kilometer range)."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input GPX file"
    )

    parser.add_argument(
        "--output",
        default="trimmed.gpx",
        help="Path to output GPX file (default: trimmed.gpx)"
    )

    parser.add_argument(
        "--start-km",
        type=float,
        required=True,
        help="Start distance in kilometers (e.g. 10.5)"
    )

    parser.add_argument(
        "--end-km",
        type=float,
        required=True,
        help="End distance in kilometers (e.g. 30.0)"
    )

    return parser.parse_args()


def validate_inputs(args):
    if not os.path.isfile(args.input):
        sys.exit(f"❌ Error: Input file not found: {args.input}")

    if args.start_km < 0 or args.end_km < 0:
        sys.exit("❌ Error: start-km and end-km must be positive numbers")

    if args.start_km >= args.end_km:
        sys.exit("❌ Error: start-km must be less than end-km")


def trim_gpx_by_distance(input_path, output_path, start_km, end_km):
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            gpx = gpxpy.parse(f)
    except Exception as e:
        sys.exit(f"❌ Error: Failed to parse GPX file: {e}")

    if not gpx.tracks:
        sys.exit("❌ Error: GPX file contains no tracks")

    new_gpx = gpxpy.gpx.GPX()
    new_track = gpxpy.gpx.GPXTrack()
    new_segment = gpxpy.gpx.GPXTrackSegment()

    new_gpx.tracks.append(new_track)
    new_track.segments.append(new_segment)

    cumulative_km = 0.0
    prev_point = None
    kept_points = 0

    for track in gpx.tracks:
        for segment in track.segments:
            for point in segment.points:
                if prev_point:
                    distance = geodesic(
                        (prev_point.latitude, prev_point.longitude),
                        (point.latitude, point.longitude)
                    ).km
                    cumulative_km += distance

                if start_km <= cumulative_km <= end_km:
                    new_segment.points.append(point)
                    kept_points += 1

                prev_point = point

    if kept_points == 0:
        sys.exit(
            "❌ Error: No points found in the specified distance range.\n"
            "Check that start-km and end-km are within the track length."
        )

    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(new_gpx.to_xml())
    except Exception as e:
        sys.exit(f"❌ Error: Failed to write output GPX: {e}")

    print("✅ GPX trimmed successfully")
    print(f"   Input file : {input_path}")
    print(f"   Output file: {output_path}")
    print(f"   Range      : {start_km} km → {end_km} km")
    print(f"   Points kept: {kept_points}")


def main():
    args = parse_arguments()
    validate_inputs(args)

    trim_gpx_by_distance(
        input_path=args.input,
        output_path=args.output,
        start_km=args.start_km,
        end_km=args.end_km
    )


if __name__ == "__main__":
    main()
