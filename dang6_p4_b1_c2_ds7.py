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

def bt_dang6_p4_b1_c2_ds7(self):
    # Dạng 6: Tính tổng n chữ số thập phân đầu tiên sau dấu phẩy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        phan_nguyen = randint(1, 9)
        d1 = randint(1, 9)
        c1, c2, c3 = randint(1, 9), randint(0, 9), randint(1, 9)
        while c1 == c2 == c3:
            c3 = randint(1, 9)
        chu_ki_str = '%s%s%s' % (c1, c2, c3)
        so_str = '%s,%s(%s)' % (phan_nguyen, d1, chu_ki_str)
        
        so_nhom = randint(25, 45)
        n_chu_so = 1 + 3 * so_nhom
        tong_ck = c1 + c2 + c3
        tong_kq = d1 + so_nhom * tong_ck
        
        noidungcauhoi = ("""Cho số thập phân vô hạn tuần hoàn $M = %s$. Tính tổng của $%s$ chữ số thập phân đầu tiên đứng sau dấu phẩy của số $M$.""" % (so_str, n_chu_so))
        
        loigiai = ("""Ta viết khai triển phần thập phân của số $M = %s = %s,%s%s%s...$\\\\*
Trong $%s$ chữ số thập phân đầu tiên đứng sau dấu phẩy của $M$:
\\begin{itemize}
\\item Chữ số thập phân thứ nhất là $%s$.
\\item Số chữ số thập phân còn lại là: $%s - 1 = %s$ (chữ số).
\\end{itemize}
Vì chu kì $(%s)$ gồm $3$ chữ số nên $%s$ chữ số tiếp theo gồm đúng: $%s : 3 = %s$ (chu kì trọn vẹn).\\\\*
Tổng các chữ số trong mỗi chu kì là: $%s + %s + %s = %s$.\\\\*
Do đó, tổng của $%s$ chữ số thập phân đầu tiên đứng sau dấu phẩy của số $M$ là:\\\\*
$$S = %s + %s \\cdot %s = %s + %s = %s$$""" % (
            so_str, phan_nguyen, d1, chu_ki_str, chu_ki_str,
            n_chu_so, d1, n_chu_so, n_chu_so - 1,
            chu_ki_str, n_chu_so - 1, n_chu_so - 1, so_nhom,
            c1, c2, c3, tong_ck,
            n_chu_so, d1, so_nhom, tong_ck, d1, so_nhom * tong_ck, tong_kq
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
