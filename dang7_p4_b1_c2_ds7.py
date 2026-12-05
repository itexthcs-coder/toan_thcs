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

def bt_dang7_p4_b1_c2_ds7(self):
    # Dạng 7: Tìm điều kiện của tham số để phân số viết được dưới dạng số thập phân hữu hạn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 4, 5, 7, 8])
        k_b = randint(1, 3)
        b = 3 * k_b
        max_n = randint(13, 18)
        
        nghiem = [n for n in range(1, max_n + 1) if (a * n + b) % 3 == 0]
        nghiem_str = '; '.join(str(n) for n in nghiem)
        
        noidungcauhoi = ("""Cho phân số $P = \\dfrac{%sn + %s}{60}$ với $n \\in \\mathbb{N}$ và $1 \\le n \\le %s$. Tìm tất cả các giá trị của $n$ để phân số $P$ viết được dưới dạng số thập phân hữu hạn.""" % (a, b, max_n))
        
        loigiai = ("""Ta phân tích mẫu số $60$ ra thừa số nguyên tố: $60 = 2^2 \\cdot 3 \\cdot 5$.\\\\*
Để phân số $P = \\dfrac{%sn + %s}{60}$ viết được dưới dạng số thập phân hữu hạn thì khi rút gọn về phân số tối giản, mẫu số của $P$ không được có ước nguyên tố khác $2$ và $5$.\\\\*
Điều này xảy ra khi và chỉ khi tử số chia hết cho $3$, tức là $(%sn + %s) \\vdots 3$.\\\\*
Vì $%s \\vdots 3$ nên để $(%sn + %s) \\vdots 3$ thì $%sn \\vdots 3$.\\\\*
Mà $\\text{ƯCLN}(%s, 3) = 1$ nên suy ra $n \\vdots 3$.\\\\*
Kết hợp với điều kiện $n \\in \\mathbb{N}$ và $1 \\le n \\le %s$, ta tìm được các giá trị thỏa mãn là: $n \\in \\{%s\\}$.""" % (
            a, b, a, b, b, a, b, a, a, max_n, nghiem_str
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
