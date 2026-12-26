"""Run the whole pipeline: python src/run_all.py"""
import clean_explore, analysis, build_excel, make_layout, build_report

clean_explore.main()
analysis.main()
make_layout.main()
build_excel.main()
build_report.main()
