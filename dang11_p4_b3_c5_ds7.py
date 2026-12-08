# -*- coding: utf-8 -*-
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
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val)
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    return s.replace('.', ',')
def bt_dang11_p4_b3_c5_ds7(self):
    # Dạng 11: Phát hiện và hiệu chỉnh sai sót trong biểu đồ đoạn thẳng cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        y0 = randint(2016, 2019)
        y1 = y0 + 1
        y2 = y1 + 2
        y3 = y2 + 3
        v0 = randint(10, 20)
        rate = randint(4, 8)
        v1 = v0 + 1 * rate
        v2 = v1 + 2 * rate
        v3 = v2 + 3 * rate
        d1 = v1 - v0
        d2 = v2 - v1
        d3 = v3 - v2
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Năm & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Giá trị & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (y0, y1, y2, y3, v0, v1, v2, v3)
        
        noidungcauhoi = (
            '''Một bạn học sinh vẽ biểu đồ đoạn thẳng cho bảng số liệu sau:%s
Bạn học sinh đặt các mốc năm $%s, %s, %s, %s$ cách đều nhau trên trục ngang mỗi khoảng $2\\text{ cm}$ và kết luận: \\textit{"Tốc độ tăng qua các giai đoạn là không đều vì mức tăng lần lượt là $%s$, $%s$, $%s$"}. Hãy chỉ ra sai lầm về mặt toán học trong cách vẽ trục ngang và nhận xét của bạn học sinh.'''
            % (bang, y0, y1, y2, y3, d1, d2, d3)
        )
        
        loigiai = (
            '''Nhận xét và cách vẽ của bạn học sinh mắc hai sai lầm cơ bản sau:\\\\*
1. \\textbf{Sai lầm về tỉ lệ trên trục ngang:} Khoảng cách thời gian giữa các mốc năm liên tiếp không đều nhau:\\\\*
- Từ $%s$ đến $%s$ là $1$ năm;\\\\*
- Từ $%s$ đến $%s$ là $2$ năm;\\\\*
- Từ $%s$ đến $%s$ là $3$ năm.\\\\*
Do đó, trên trục ngang không được đặt các mốc cách đều $2\\text{ cm}$ mà phải đặt theo đúng tỉ lệ thời gian $1 : 2 : 3$ (ví dụ: $1\\text{ cm}$, $2\\text{ cm}$ và $3\\text{ cm}$).\\\\*
2. \\textbf{Sai lầm về đánh giá tốc độ tăng:} Tốc độ tăng trung bình mỗi năm trong từng giai đoạn là:\\\\*
- Giai đoạn $%s$--$%s$: $\\dfrac{%s - %s}{1} = %s$ (đơn vị/năm);\\\\*
- Giai đoạn $%s$--$%s$: $\\dfrac{%s - %s}{2} = %s$ (đơn vị/năm);\\\\*
- Giai đoạn $%s$--$%s$: $\\dfrac{%s - %s}{3} = %s$ (đơn vị/năm).\\\\*
Như vậy tốc độ tăng của đại lượng là hoàn toàn đều nhau ($%s$ đơn vị/năm). Nếu vẽ đúng tỉ lệ trục ngang thì tất cả các điểm biểu diễn sẽ nằm thẳng hàng.'''
            % (
                y0, y1, y1, y2, y2, y3,
                y0, y1, v1, v0, rate,
                y1, y2, v2, v1, rate,
                y2, y3, v3, v2, rate,
                rate
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
