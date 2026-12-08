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
def bt_dang5_p4_b3_c5_ds7(self):
    # Dạng 5: Bài toán tối ưu hóa cách chọn khoảng chia đơn vị và gốc trục đứng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        base = choice([380, 480, 580, 680])
        vals = [base + randint(1, 4), base + randint(5, 8), base + randint(10, 14), base + randint(6, 9), base + randint(15, 19)]
        v_min = min(vals)
        v_max = max(vals)
        bien_do = v_max - v_min
        top_bad = base + 20
        step_bad = 100
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Mốc thời gian & Mốc $1$ & Mốc $2$ & Mốc $3$ & Mốc $4$ & Mốc $5$ \\\\ \\hline\n'
            'Giá trị $M$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % tuple(vals)
        
        noidungcauhoi = (
            '''Cho bảng số liệu về một đại lượng $M$ qua $5$ mốc thời gian:%s
Một học sinh dự định vẽ trục đứng bắt đầu từ $0$ đến $%s$ với mỗi khoảng chia ứng với $%s$ đơn vị. Hãy phân tích nhược điểm trực quan của cách vẽ này và đề xuất một cách chọn gốc trục đứng cùng khoảng chia đơn vị hợp lý hơn (nêu rõ số khoảng chia cần dùng).'''
            % (bang, top_bad, step_bad)
        )
        
        loigiai = (
            '''Giá trị nhỏ nhất trong bảng là $%s$ và giá trị lớn nhất là $%s$, nên toàn bộ dữ liệu chỉ dao động trong một khoảng rất hẹp có biên độ là:\\\\*
$%s - %s = %s$ (đơn vị).\\\\*
- \\textbf{Nhược điểm của cách vẽ bắt đầu từ $0$:} Nếu chia trục đứng từ $0$ đến $%s$ với mỗi khoảng chia ứng với $%s$ đơn vị, thì toàn bộ $5$ điểm dữ liệu sẽ nằm chen chúc trong một phần nhỏ của một ô chia (tỉ lệ $\\dfrac{%s}{%s}$ chiều cao một ô), khiến đường gấp khúc gần như nằm ngang và rất khó quan sát rõ xu thế tăng, giảm giữa các mốc thời gian.\\\\*
- \\textbf{Đề xuất cách chọn hợp lý:} Nên chọn gốc trục đứng bắt đầu từ $%s$ đến $%s$, mỗi khoảng chia ứng với $2$ đơn vị (tổng cộng $10$ khoảng chia) hoặc mỗi khoảng chia ứng với $4$ đơn vị (tổng cộng $5$ khoảng chia). Khi đó độ dốc của các đoạn thẳng sẽ thể hiện rõ nét sự biến thiên của đại lượng $M$.'''
            % (
                v_min, v_max,
                v_max, v_min, bien_do,
                top_bad, step_bad, bien_do, step_bad,
                base, top_bad
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
