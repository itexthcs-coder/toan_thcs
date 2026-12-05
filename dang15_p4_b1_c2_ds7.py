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

def bt_dang15_p4_b1_c2_ds7(self):
    # Dạng 15: Chứng minh quy luật đặc biệt của chu kì phân số (dạng số vòng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tu_hoi = random.choice([4, 5, 6])
        map_ck = {
            1: '142857',
            2: '285714',
            3: '428571',
            4: '571428',
            5: '714285',
            6: '857142'
        }
        ck_hoi = map_ck[tu_hoi]
        
        noidungcauhoi = ("""Viết các phân số $\\dfrac{1}{7}$; $\\dfrac{2}{7}$; $\\dfrac{3}{7}$ dưới dạng số thập phân vô hạn tuần hoàn. Từ quy luật nhận thấy, không cần thực hiện phép chia, hãy suy ra dạng số thập phân vô hạn tuần hoàn viết gọn của phân số $\\dfrac{%s}{7}$ và tính tổng các chữ số trong chu kì của số đó.""" % tu_hoi)
        
        loigiai = ("""Thực hiện phép chia tử cho mẫu, ta viết được ba phân số đầu tiên dưới dạng số thập phân vô hạn tuần hoàn:\\\\*
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Phân số & Dạng thập phân viết gọn & Chu kì \\\\
\\hline
$\\dfrac{1}{7}$ & $0,(142857)$ & $142857$ \\\\
\\hline
$\\dfrac{2}{7}$ & $0,(285714)$ & $285714$ \\\\
\\hline
$\\dfrac{3}{7}$ & $0,(428571)$ & $428571$ \\\\
\\hline
\\end{tabular}
\\end{center}
Ta nhận thấy chu kì của các phân số $\\dfrac{k}{7}$ ($k \\in \\{1; 2; 3; 4; 5; 6\\}$) đều là hoán vị vòng quanh của $6$ chữ số $1; 4; 2; 8; 5; 7$ bắt đầu từ chữ số thương đầu tiên của phép chia $k$ cho $7$.\\\\*
Vì $\\dfrac{%s}{7} = %s \\cdot \\dfrac{1}{7} = %s \\cdot 0,142857... = 0,%s...$ nên dạng viết gọn là:
$$\\dfrac{%s}{7} = 0,(%s)$$
Tổng các chữ số trong chu kì của phân số $\\dfrac{%s}{7}$ là: $1 + 4 + 2 + 8 + 5 + 7 = 27$.""" % (
            tu_hoi, tu_hoi, tu_hoi, ck_hoi, tu_hoi, ck_hoi, tu_hoi
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
