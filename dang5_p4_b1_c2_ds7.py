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

def bt_dang5_p4_b1_c2_ds7(self):
    # Dạng 5: Tìm chữ số thập phân ở vị trí thứ n (n rất lớn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tu = random.choice([i for i in range(11, 73) if i % 2 != 0 and i % 37 != 0])
        mau = 74
        
        rem = (tu % mau) * 10
        d_first = rem // mau
        rem = (rem % mau) * 10
        c1 = rem // mau
        rem = (rem % mau) * 10
        c2 = rem // mau
        rem = (rem % mau) * 10
        c3 = rem // mau
        
        chu_ki_str = '%s%s%s' % (c1, c2, c3)
        thap_phan_str = '0,%s(%s)' % (d_first, chu_ki_str)
        
        vi_tri = randint(2025, 2035)
        so_sau_d1 = vi_tri - 1
        thuong = so_sau_d1 // 3
        du = so_sau_d1 % 3
        
        if du == 1:
            chu_so_kq = c1
            giai_thich_du = 'dư $1$ nên chữ số thứ $%s$ là chữ số đầu tiên của chu kì, tức là chữ số $%s$' % (vi_tri, chu_so_kq)
        elif du == 2:
            chu_so_kq = c2
            giai_thich_du = 'dư $2$ nên chữ số thứ $%s$ là chữ số thứ hai của chu kì, tức là chữ số $%s$' % (vi_tri, chu_so_kq)
        else:
            chu_so_kq = c3
            giai_thich_du = 'chia hết (dư $0$) nên chữ số thứ $%s$ là chữ số cuối cùng của chu kì, tức là chữ số $%s$' % (vi_tri, chu_so_kq)
            
        noidungcauhoi = ("""Viết phân số $\\dfrac{%s}{%s}$ dưới dạng số thập phân vô hạn tuần hoàn rồi xác định chữ số thập phân thứ $%s$ đứng sau dấu phẩy của số đó.""" % (tu, mau, vi_tri))
        
        loigiai = ("""Thực hiện phép chia tử cho mẫu, ta viết được phân số $\\dfrac{%s}{%s}$ dưới dạng số thập phân vô hạn tuần hoàn như sau:\\\\*
$$\\dfrac{%s}{%s} = 0,%s%s%s... = %s$$
Ta thấy phần thập phân của số $%s$ gồm chữ số đầu tiên là $%s$, tiếp theo là chu kì $(%s)$ gồm $3$ chữ số lặp lại vô hạn lần:\\\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|c|c|c|}
\\hline
Vị trí sau dấu phẩy & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ & $7$ \\\\
\\hline
Chữ số tương ứng & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Không kể chữ số thập phân thứ nhất là $%s$, từ chữ số thứ $2$ đến chữ số thứ $%s$ có tất cả: $%s - 1 = %s$ (chữ số).\\\\*
Thực hiện phép chia có dư: $%s = 3 \\cdot %s + %s$ (%s).\\\\*
Vậy chữ số thập phân thứ $%s$ đứng sau dấu phẩy của số đó là chữ số $%s$.""" % (
            tu, mau, tu, mau, d_first, chu_ki_str, chu_ki_str, thap_phan_str,
            thap_phan_str, d_first, chu_ki_str,
            d_first, c1, c2, c3, c1, c2, c3,
            d_first, vi_tri, vi_tri, so_sau_d1,
            so_sau_d1, thuong, du, giai_thich_du,
            vi_tri, chu_so_kq
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
