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
def bt_dang14_p4_b3_c5_ds7(self):
    # Dạng 14: Xác định điều kiện của tham số để biểu đồ có tính chất đơn điệu và cắt nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = randint(2, 4)
        b = randint(3, 7)
        x_cut = choice([2, 3])
        k = randint(2, 5)
        val_cut = a * x_cut + b
        m = val_cut + k * x_cut
        
        noidungcauhoi = (
            '''Trên cùng một hệ trục của biểu đồ đoạn thẳng với các mốc thời gian nguyên $x \\in \\{1; 2; 3; 4\\}$, người ta vẽ hai đường gấp khúc biểu diễn giá trị của hai biểu thức $A = %sx + %s$ và $B = %s - kx$ (trong đó $k$ là số nguyên dương). Tìm giá trị của $k$ để đường biểu diễn của $A$ đi lên, đường biểu diễn của $B$ đi xuống và hai đường này cắt nhau tại đúng mốc thời gian $x = %s$.'''
            % (a, b, m, x_cut)
        )
        
        loigiai = (
            '''- Khi $x$ tăng từ $1$ đến $4$, giá trị của $A = %sx + %s$ tăng dần (từ $%s$ lên $%s$) nên đường biểu diễn của $A$ luôn đi lên.\\\\*
- Vì $k$ là số nguyên dương ($k > 0$) nên khi $x$ tăng, $kx$ tăng, dẫn đến giá trị của $B = %s - kx$ giảm dần, do đó đường biểu diễn của $B$ luôn đi xuống.\\\\*
- Để hai đường biểu diễn cắt nhau tại đúng mốc thời gian $x = %s$, giá trị của $A$ và $B$ tại $x = %s$ phải bằng nhau:\\\\*
$%s \\cdot %s + %s = %s - k \\cdot %s$\\\\*
$%s = %s - %sk$\\\\*
$%sk = %s - %s = %s \\Rightarrow k = %s$.\\\\*
Giá trị $k = %s$ là số nguyên dương nên thỏa mãn yêu cầu bài toán.'''
            % (
                a, b, a + b, 4 * a + b,
                m,
                x_cut, x_cut,
                a, x_cut, b, m, x_cut,
                val_cut, m, x_cut,
                x_cut, m, val_cut, m - val_cut, k,
                k
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
