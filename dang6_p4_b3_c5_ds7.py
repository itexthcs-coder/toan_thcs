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
def bt_dang6_p4_b3_c5_ds7(self):
    # Dạng 6: Phân tích biến thiên độ dốc khi thay đổi tỉ lệ trục tung
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        s1, s2, delta = choice([
            (10, 6, 30),
            (12, 8, 24),
            (15, 10, 30),
            (20, 12, 60),
            (8, 5, 40)
        ])
        h1 = Decimal(delta) / Decimal(s1)
        h2 = Decimal(delta) / Decimal(s2)
        chenh = h2 - h1
        ti_so = frac(s1, s2)
        
        noidungcauhoi = (
            '''Trên biểu đồ đoạn thẳng thứ nhất, trục đứng được chia theo tỉ lệ $1\\text{ cm}$ ứng với $%s$ đơn vị, đoạn thẳng nối hai mốc thời gian liên tiếp có độ tăng là $%s$ đơn vị. Trên biểu đồ thứ hai biểu diễn cùng bộ dữ liệu đó, người ta giữ nguyên trục ngang nhưng điều chỉnh trục đứng sao cho $1\\text{ cm}$ ứng với $%s$ đơn vị. Hỏi chiều cao thẳng đứng của đoạn thẳng đó trên biểu đồ thứ hai thay đổi như thế nào so với biểu đồ thứ nhất?'''
            % (s1, delta, s2)
        )
        
        loigiai = (
            '''Trên biểu đồ đoạn thẳng thứ nhất, chiều cao thẳng đứng trên giấy của đoạn thẳng ứng với độ tăng $%s$ đơn vị là:\\\\*
$%s : %s = %s\\text{ (cm)}$.\\\\*
Trên biểu đồ đoạn thẳng thứ hai, chiều cao thẳng đứng trên giấy của đoạn thẳng đó là:\\\\*
$%s : %s = %s\\text{ (cm)}$.\\\\*
So với biểu đồ thứ nhất, chiều cao thẳng đứng của đoạn thẳng trên biểu đồ thứ hai tăng thêm:\\\\*
$%s - %s = %s\\text{ (cm)}$ (tức là gấp $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ lần), làm cho đoạn thẳng trên biểu đồ thứ hai trở nên dốc hơn rõ rệt.'''
            % (
                delta, delta, s1, fmt_vn(h1),
                delta, s2, fmt_vn(h2),
                fmt_vn(h2), fmt_vn(h1), fmt_vn(chenh),
                fmt_vn(h2), fmt_vn(h1), ti_so.numerator, ti_so.denominator
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
