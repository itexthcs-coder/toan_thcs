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
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang1_p4_b1_c2_ds7(self):
    # Dạng 1: Đổi số thập phân vô hạn tuần hoàn đơn sang phân số tối giản
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        c1 = randint(2, 8)
        f1 = Rational(c1, 9)
        
        int2 = randint(1, 5)
        c2 = random.choice([i for i in range(12, 98) if i % 11 != 0])
        f2 = -(int2 + Rational(c2, 99))
        f2_sub = Rational(c2, 99)
        
        int3 = randint(1, 4)
        c3 = random.choice([i for i in range(102, 998) if i % 111 != 0])
        f3 = int3 + Rational(c3, 999)
        f3_sub = Rational(c3, 999)
        
        str_a = '0,(%s)' % c1
        str_b = '-%s,(%s)' % (int2, c2)
        str_c = '%s,(%s)' % (int3, c3)
        
        noidungcauhoi = ("""Viết các số thập phân vô hạn tuần hoàn sau dưới dạng phân số tối giản:\\\\*
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
$a = %s$ & $b = %s$ & $c = %s$ \\\\
\\hline
\\end{tabular}
\\end{center}""" % (str_a, str_b, str_c))
        
        loigiai = ("""Áp dụng quy tắc đổi số thập phân vô hạn tuần hoàn đơn sang phân số: $0,(1) = \\dfrac{1}{9}$; $0,(01) = \\dfrac{1}{99}$; $0,(001) = \\dfrac{1}{999}$, ta có:\\\\*
\\begin{enumEX}[a)]{1}
\\item $a = %s = %s \\cdot 0,(1) = \\dfrac{%s}{9} = %s$.
\\item $b = %s = -\\left(%s + %s \\cdot 0,(01)\\right) = -\\left(%s + \\dfrac{%s}{99}\\right) = -\\left(%s + %s\\right) = %s$.
\\item $c = %s = %s + %s \\cdot 0,(001) = %s + \\dfrac{%s}{999} = %s + %s = %s$.
\\end{enumEX}""" % (
            str_a, c1, c1, latex(f1),
            str_b, int2, c2, int2, c2, int2, latex(f2_sub), latex(f2),
            str_c, int3, c3, int3, c3, int3, latex(f3_sub), latex(f3)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
