import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang20_p4_b1_c9_ds6(self):
    tot = random.choice([100, 120, 150])
    a = random.choice([30, 36, 42])
    b = random.choice([18, 24, 28])
    c = random.choice([12, 16, 20])
    rem = tot - a - b - c
    # Doan tho hoac ban tin dia danh thuc te
    city_set = random.choice([
        ('Đồng bằng sông Cửu Long', ['Long An', 'Tiền Giang', 'Bến Tre', 'Vĩnh Long', 'Cần Thơ', 'Đồng Tháp', 'Cà Mau']),
        ('Bắc Trung Bộ', ['Thanh Hóa', 'Nghệ An', 'Hà Tĩnh', 'Quảng Bình', 'Quảng Trị', 'Thừa Thiên Huế']),
    ])
    region, cities = city_set
    noidungcauhoi = (
        'Đọc đoạn thông tin tổng hợp sau về một đợt phát động trồng cây xanh ở các tỉnh vùng %s:\\\\\n'
        '``Toàn vùng dự kiến trồng $%d$ nghìn cây xanh tại các địa phương %s. Trong đợt $1$, ba địa phương đầu tiên gồm %s, %s, %s lần lượt trồng được $%d$ nghìn cây, $%d$ nghìn cây và $%d$ nghìn cây; số cây còn lại phân bổ cho các tỉnh khác trong vùng.\'\'\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy phân loại các thông tin nêu trong đoạn tin trên: đâu là dữ liệu không phải là số, đâu là số liệu? Nhóm học sinh lấy số liệu từ bản tin trên là áp dụng phương pháp thu thập dữ liệu nào?\n'
        '\\item Lập bảng thống kê số cây trồng được (đơn vị: nghìn cây) cho ba địa phương đầu tiên cùng nhóm ``Các tỉnh khác\'\' và tính tỉ lệ phần trăm số cây đã trồng được ở ba địa phương đầu tiên so với toàn vùng.\n'
        '\\end{enumEX}'
    ) % (region, tot, ', '.join(cities), cities[0], cities[1], cities[2], a, b, c)
    s3 = a + b + c
    pct3 = _fmt_dec((Decimal(s3 * 100) / Decimal(tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân loại dữ liệu:\\\\\n'
        '- Dữ liệu không phải là số: tên vùng (%s) và tên các địa phương (%s).\\\\\n'
        '- Số liệu: các số lượng cây trồng được tính bằng nghìn cây ($%d, %d, %d, %d$).\\\\\n'
        'Lấy số liệu từ đoạn bản tin đã công bố thuộc phương pháp \\textbf{thu thập dữ liệu từ những nguồn có sẵn}.\n'
        '\\item Số cây phân bổ cho các tỉnh khác trong vùng là: $%d - (%d + %d + %d) = %d$ (nghìn cây).\\\\\n'
        'Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Địa phương & %s & %s & %s & Các tỉnh khác \\\\\n'
        '\\hline\n'
        'Số cây (nghìn cây) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Tổng số cây ở ba địa phương đầu là $%d$ nghìn cây, chiếm tỉ lệ: $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (region, ', '.join(cities), tot, a, b, c, tot, a, b, c, rem, cities[0], cities[1], cities[2], a, b, c, rem, s3, s3, tot, pct3)
    return _p4_wrap(noidungcauhoi, loigiai)
