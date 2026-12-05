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

def bt_dang13_p4_b1_c2_ds7(self):
    # Dạng 13: Bài toán tìm chữ số ẩn trong phép đổi phân số sang số thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        x_val = randint(5, 9)
        y_val = randint(1, x_val - 1)
        while x_val == y_val:
            y_val = randint(1, x_val - 1)
        tong = x_val + y_val
        hieu = x_val - y_val
        tu = x_val * 10 + y_val
        f_kq = Rational(tu, 99)
        
        noidungcauhoi = ("""Biết rằng phân số $\\dfrac{\\overline{ab}}{99}$ (với $\\overline{ab}$ là số tự nhiên có hai chữ số, $a \\neq b$) khi viết dưới dạng số thập phân vô hạn tuần hoàn có dạng $0,(xy)$ và thỏa mãn $x + y = %s$, $x - y = %s$. Tìm phân số tối giản của $\\dfrac{\\overline{ab}}{99}$.""" % (tong, hieu))
        
        loigiai = ("""Vì $x + y = %s$ và $x - y = %s$ nên ta tìm được:\\\\*
$x = (%s + %s) : 2 = %s$;\\\\*
$y = (%s - %s) : 2 = %s$.\\\\*
Do đó, số thập phân vô hạn tuần hoàn đã cho là $0,(%s%s)$.\\\\*
Đổi số thập phân $0,(%s%s)$ ra phân số, ta được:\\\\*
$$0,(%s%s) = %s%s \\cdot 0,(01) = %s%s \\cdot \\dfrac{1}{99} = \\dfrac{%s%s}{99}$$
Suy ra $\\overline{ab} = %s%s$.\\\\*
Rút gọn phân số $\\dfrac{%s}{99}$ về phân số tối giản, ta được: $\\dfrac{%s}{99} = %s$.""" % (
            tong, hieu, tong, hieu, x_val, tong, hieu, y_val,
            x_val, y_val, x_val, y_val,
            x_val, y_val, x_val, y_val, x_val, y_val, x_val, y_val,
            x_val, y_val, tu, tu, latex(f_kq)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
