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

def bt_dang9_p4_b1_c2_ds7(self):
    # Dạng 9: Sắp xếp thứ tự các số thập phân vô hạn tuần hoàn gần nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d1 = randint(1, 5)
        d2 = randint(d1 + 1, 7)
        d3 = randint(d2 + 1, 9)
        
        s_a = '0,%s(%s%s)' % (d1, d2, d3)
        s_b = '0,(%s%s%s)' % (d1, d2, d3)
        s_c = '0,%s%s(%s)' % (d1, d2, d3)
        s_d = '0,%s%s%s' % (d1, d2, d3)
        
        noidungcauhoi = ("""Sắp xếp các số hữu tỉ sau theo thứ tự từ bé đến lớn:\\\\*
$$a = %s; \\quad b = %s; \\quad c = %s; \\quad d = %s$$""" % (s_a, s_b, s_c, s_d))
        
        loigiai = ("""Ta viết khai triển $5$ chữ số thập phân đầu tiên đứng sau dấu phẩy của mỗi số để dễ so sánh:\\\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|c|}
\\hline
Số & Hàng phần mười & Hàng phần trăm & Hàng phần nghìn & Hàng phần chục nghìn & Hàng phần trăm nghìn \\\\
\\hline
$a = %s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
$b = %s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
$c = %s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
$d = %s$ & $%s$ & $%s$ & $%s$ & $0$ & $0$ \\\\
\\hline
\\end{tabular}
\\end{center}
So sánh các chữ số ở cùng một hàng từ trái sang phải, ta thấy ba chữ số thập phân đầu tiên của bốn số đều giống nhau ($%s%s%s$).\\\\*
Ở hàng phần chục nghìn, ta có: $0 < %s < %s < %s$.\\\\*
Do đó: $%s < %s < %s < %s$.\\\\*
Vậy thứ tự từ bé đến lớn là: $%s$; $%s$; $%s$; $%s$.""" % (
            s_a, d1, d2, d3, d2, d3,
            s_b, d1, d2, d3, d1, d2,
            s_c, d1, d2, d3, d3, d3,
            s_d, d1, d2, d3,
            d1, d2, d3,
            d1, d2, d3,
            s_d, s_b, s_a, s_c,
            s_d, s_b, s_a, s_c
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
