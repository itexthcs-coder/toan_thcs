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

def bt_dang2_p4_b1_c2_ds7(self):
    # Dạng 2: Đổi số thập phân vô hạn tuần hoàn tạp sang phân số tối giản
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d1 = randint(1, 8)
        ck1 = random.choice([i for i in range(12, 98) if i % 11 != 0])
        str_x = '0,%s(%s)' % (d1, ck1)
        f_ck1 = Rational(ck1, 99)
        f_10x = d1 + f_ck1
        f_x = f_10x / 10
        
        int2 = randint(1, 4)
        d2 = randint(11, 89)
        ck2 = randint(1, 8)
        str_y = '%s,%s(%s)' % (int2, d2, ck2)
        int_100y = int2 * 100 + d2
        f_ck2 = Rational(ck2, 9)
        f_100y = int_100y + f_ck2
        f_y = f_100y / 100
        
        noidungcauhoi = ("""Bằng cách nhân với lũy thừa thích hợp của $10$ để đưa về số thập phân vô hạn tuần hoàn đơn, hãy biểu diễn các số sau dưới dạng phân số tối giản:\\\\*
\\begin{center}
\\begin{tabular}{|c|c|}
\\hline
$x = %s$ & $y = %s$ \\\\
\\hline
\\end{tabular}
\\end{center}""" % (str_x, str_y))
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Đặt $x = %s$. Nhân cả hai vế với $10$, ta được:\\\\*
$10x = %s,(%s) = %s + %s \\cdot 0,(01) = %s + %s = %s$.\\\\*
Suy ra $x = %s : 10 = %s$.
\\item Đặt $y = %s$. Nhân cả hai vế với $100$, ta được:\\\\*
$100y = %s,(%s) = %s + %s \\cdot 0,(1) = %s + %s = %s$.\\\\*
Suy ra $y = %s : 100 = %s$.
\\end{enumEX}""" % (
            str_x, d1, ck1, d1, ck1, d1, latex(f_ck1), latex(f_10x),
            latex(f_10x), latex(f_x),
            str_y, int_100y, ck2, int_100y, ck2, int_100y, latex(f_ck2), latex(f_100y),
            latex(f_100y), latex(f_y)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
