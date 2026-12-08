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
def bt_dang10_p4_b3_c5_ds7(self):
    # Dạng 10: Suy luận ngược từ chuỗi phần trăm thay đổi qua các mốc thời gian
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v1 = choice([200, 300, 400, 500])
        p1, p2, p3 = choice([
            (25, 20, 15),
            (20, 25, 30),
            (50, 20, 10),
            (10, 20, 25),
            (40, 25, 20)
        ])
        v2 = int(v1 * (100 + p1) // 100)
        v3 = int(v2 * (100 - p2) // 100)
        v4 = int(v3 * (100 + p3) // 100)
        
        hs1 = fmt_vn(Decimal(100 + p1) / Decimal(100))
        hs2 = fmt_vn(Decimal(100 - p2) / Decimal(100))
        hs3 = fmt_vn(Decimal(100 + p3) / Decimal(100))
        
        if v4 > v1:
            so_sanh = 'cao hơn điểm $T_1$ là $%s - %s = %s$ đơn vị' % (v4, v1, v4 - v1)
        elif v4 < v1:
            so_sanh = 'thấp hơn điểm $T_1$ là $%s - %s = %s$ đơn vị' % (v1, v4, v1 - v4)
        else:
            so_sanh = 'ngang bằng với điểm $T_1$ (chênh lệch $0$ đơn vị)'
        
        noidungcauhoi = (
            '''Một biểu đồ đoạn thẳng có $4$ mốc thời gian liên tiếp $T_1, T_2, T_3, T_4$. Biết giá trị tại mốc $T_1$ là $%s$. Từ $T_1$ sang $T_2$ giá trị tăng $%s\\%%$; từ $T_2$ sang $T_3$ giá trị giảm $%s\\%%$; từ $T_3$ sang $T_4$ giá trị tăng $%s\\%%$. Hãy tính giá trị tại các điểm $T_2, T_3, T_4$ và nhận xét xem điểm $T_4$ nằm cao hơn hay thấp hơn điểm $T_1$ bao nhiêu đơn vị.'''
            % (v1, p1, p2, p3)
        )
        
        loigiai = (
            '''Giá trị của đại lượng tại các mốc thời gian tiếp theo là:\\\\*
- Tại mốc $T_2$ (tăng $%s\\%%$ so với $T_1$): $%s \\cdot (100\\%% + %s\\%%) = %s \\cdot %s = %s$.\\\\*
- Tại mốc $T_3$ (giảm $%s\\%%$ so với $T_2$): $%s \\cdot (100\\%% - %s\\%%) = %s \\cdot %s = %s$.\\\\*
- Tại mốc $T_4$ (tăng $%s\\%%$ so với $T_3$): $%s \\cdot (100\\%% + %s\\%%) = %s \\cdot %s = %s$.\\\\*
Nhận xét: Trên biểu đồ đoạn thẳng, điểm $T_4$ nằm %s.'''
            % (
                p1, v1, p1, v1, hs1, v2,
                p2, v2, p2, v2, hs2, v3,
                p3, v3, p3, v3, hs3, v4,
                so_sanh
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
