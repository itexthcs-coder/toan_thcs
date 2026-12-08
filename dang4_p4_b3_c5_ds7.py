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
def bt_dang4_p4_b3_c5_ds7(self):
    # Dạng 4: Khôi phục bảng số liệu từ biểu đồ đoạn thẳng bị che khuất một phần giá trị
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n1 = randint(8, 16)
        step1 = randint(4, 9)
        n2 = n1 + step1
        n3 = n2 + step1
        k = choice([2, 3, 4])
        step2 = randint(3, 6)
        n4 = n3 + step2
        n5 = n4 + k * step2
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Ngày & Ngày $1$ & Ngày $2$ & Ngày $3$ & Ngày $4$ & Ngày $5$ \\\\ \\hline\n'
            'Giá trị & $%s$ & $?$ & $%s$ & $?$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (n1, n3, n5)
        
        noidungcauhoi = (
            '''Một biểu đồ đoạn thẳng biểu diễn một dãy $5$ số nguyên dương tăng dần qua $5$ ngày. Do vết mực che mất số liệu ngày thứ $2$ và ngày thứ $4$, người ta chỉ đọc được bảng số liệu sau:%s
Biết rằng mức tăng từ ngày $1$ sang ngày $2$ bằng mức tăng từ ngày $2$ sang ngày $3$; còn mức tăng từ ngày $4$ sang ngày $5$ gấp $%s$ lần mức tăng từ ngày $3$ sang ngày $4$. Hãy khôi phục đầy đủ bảng số liệu trên.'''
            % (bang, k)
        )
        
        loigiai = (
            '''Gọi giá trị của ngày $2$ và ngày $4$ lần lượt là $x$ và $y$ ($x, y \\in \\mathbb{N}^*$).\\\\*
Theo đề bài, mức tăng từ ngày $1$ sang ngày $2$ bằng mức tăng từ ngày $2$ sang ngày $3$, nên ta có:\\\\*
$x - %s = %s - x \\Rightarrow 2x = %s + %s = %s \\Rightarrow x = %s$.\\\\*
Mặt khác, mức tăng từ ngày $4$ sang ngày $5$ gấp $%s$ lần mức tăng từ ngày $3$ sang ngày $4$, nên ta có:\\\\*
$%s - y = %s(y - %s)$\\\\*
$%s - y = %sy - %s$\\\\*
$%sy = %s + %s = %s \\Rightarrow y = %s$.\\\\*
Vậy bảng số liệu đầy đủ qua $5$ ngày là: $%s$; $%s$; $%s$; $%s$; $%s$.'''
            % (
                n1, n3, n3, n1, n1 + n3, n2,
                k,
                n5, k, n3,
                n5, k, k * n3,
                k + 1, n5, k * n3, n5 + k * n3, n4,
                n1, n2, n3, n4, n5
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
