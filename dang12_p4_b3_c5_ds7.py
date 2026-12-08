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
def bt_dang12_p4_b3_c5_ds7(self):
    # Dạng 12: Bài toán cực trị trên biểu đồ đoạn thẳng kép (Khoảng cách lớn nhất/nhỏ nhất)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo = choice([
            ([Decimal('6.5'), Decimal('7.0'), Decimal('8.5'), Decimal('8.0'), Decimal('9.5')],
             [Decimal('8.5'), Decimal('7.5'), Decimal('7.0'), Decimal('9.0'), Decimal('8.5')]),
            ([Decimal('7.0'), Decimal('8.5'), Decimal('6.5'), Decimal('9.0'), Decimal('8.0')],
             [Decimal('7.5'), Decimal('6.5'), Decimal('8.0'), Decimal('8.0'), Decimal('9.0')]),
            ([Decimal('6.0'), Decimal('7.5'), Decimal('9.0'), Decimal('8.5'), Decimal('9.5')],
             [Decimal('8.5'), Decimal('8.0'), Decimal('7.5'), Decimal('9.5'), Decimal('8.5')])
        ])
        an, binh = bo
        diffs = [abs(an[i] - binh[i]) for i in range(5)]
        max_d = max(diffs)
        min_d = min(diffs)
        idx_max = [str(i + 1) for i in range(5) if diffs[i] == max_d]
        idx_min = [str(i + 1) for i in range(5) if diffs[i] == min_d]
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Bài kiểm tra & Bài $1$ & Bài $2$ & Bài $3$ & Bài $4$ & Bài $5$ \\\\ \\hline\n'
            'Điểm của An & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Điểm của Bình & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % tuple([fmt_vn(v) for v in an] + [fmt_vn(v) for v in binh])
        
        noidungcauhoi = (
            '''Bảng dưới đây ghi lại điểm kiểm tra môn Toán của hai bạn An và Bình qua $5$ bài kiểm tra để vẽ biểu đồ đoạn thẳng kép:%s
Hãy tính độ chênh lệch điểm tuyệt đối giữa hai bạn qua từng bài kiểm tra và xác định trên biểu đồ đoạn thẳng kép, ở bài kiểm tra nào khoảng cách thẳng đứng giữa hai điểm biểu diễn là lớn nhất, nhỏ nhất?'''
            % bang
        )
        
        loigiai = (
            '''Độ chênh lệch điểm tuyệt đối (tương ứng với khoảng cách thẳng đứng giữa hai điểm biểu diễn trên biểu đồ đoạn thẳng kép) qua từng bài kiểm tra là:\\\\*
- Bài $1$: $|%s - %s| = %s$ (điểm);\\\\*
- Bài $2$: $|%s - %s| = %s$ (điểm);\\\\*
- Bài $3$: $|%s - %s| = %s$ (điểm);\\\\*
- Bài $4$: $|%s - %s| = %s$ (điểm);\\\\*
- Bài $5$: $|%s - %s| = %s$ (điểm).\\\\*
So sánh các kết quả trên, ta thấy:\\\\*
- Khoảng cách thẳng đứng giữa hai đường biểu diễn lớn nhất là $%s$ điểm, xảy ra ở Bài %s.\\\\*
- Khoảng cách thẳng đứng giữa hai đường biểu diễn nhỏ nhất là $%s$ điểm, xảy ra ở Bài %s.'''
            % (
                fmt_vn(an[0]), fmt_vn(binh[0]), fmt_vn(diffs[0]),
                fmt_vn(an[1]), fmt_vn(binh[1]), fmt_vn(diffs[1]),
                fmt_vn(an[2]), fmt_vn(binh[2]), fmt_vn(diffs[2]),
                fmt_vn(an[3]), fmt_vn(binh[3]), fmt_vn(diffs[3]),
                fmt_vn(an[4]), fmt_vn(binh[4]), fmt_vn(diffs[4]),
                fmt_vn(max_d), ' và Bài '.join(idx_max),
                fmt_vn(min_d), ' và Bài '.join(idx_min)
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
