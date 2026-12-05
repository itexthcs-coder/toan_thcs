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

def bt_dang10_p4_b1_c2_ds7(self):
    # Dạng 10: Tìm phân số tối giản thỏa mãn điều kiện về chu kì và mẫu số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tu = random.choice([1, 2, 5])
        if tu == 1:
            giai_thich_mau = 'm \\in \\{2; 3; 4; 5; 6; 7; 8; 9\\}'
            loai_hh = '2; 4; 5; 8'
            bang_rows = (
                '$\\dfrac{1}{3}$ & $0,(3)$ & $1$ (Thỏa mãn) \\\\ \\hline\n'
                '$\\dfrac{1}{6}$ & $0,1(6)$ & $1$ (Thỏa mãn) \\\\ \\hline\n'
                '$\\dfrac{1}{7}$ & $0,(142857)$ & $6$ (Loại) \\\\ \\hline\n'
                '$\\dfrac{1}{9}$ & $0,(1)$ & $1$ (Thỏa mãn) \\\\ \\hline'
            )
            kq_str = '$\\dfrac{1}{3}$; $\\dfrac{1}{6}$; $\\dfrac{1}{9}$'
        elif tu == 2:
            giai_thich_mau = 'm \\in \\{3; 5; 7; 9\\} \\text{ (do phân số tối giản)}'
            loai_hh = '5'
            bang_rows = (
                '$\\dfrac{2}{3}$ & $0,(6)$ & $1$ (Thỏa mãn) \\\\ \\hline\n'
                '$\\dfrac{2}{7}$ & $0,(285714)$ & $6$ (Loại) \\\\ \\hline\n'
                '$\\dfrac{2}{9}$ & $0,(2)$ & $1$ (Thỏa mãn) \\\\ \\hline'
            )
            kq_str = '$\\dfrac{2}{3}$; $\\dfrac{2}{9}$'
        else:
            giai_thich_mau = 'm \\in \\{2; 3; 4; 6; 7; 8; 9\\} \\text{ (do phân số tối giản)}'
            loai_hh = '2; 4; 8'
            bang_rows = (
                '$\\dfrac{5}{3}$ & $1,(6)$ & $1$ (Thỏa mãn) \\\\ \\hline\n'
                '$\\dfrac{5}{6}$ & $0,8(3)$ & $1$ (Thỏa mãn) \\\\ \\hline\n'
                '$\\dfrac{5}{7}$ & $0,(714285)$ & $6$ (Loại) \\\\ \\hline\n'
                '$\\dfrac{5}{9}$ & $0,(5)$ & $1$ (Thỏa mãn) \\\\ \\hline'
            )
            kq_str = '$\\dfrac{5}{3}$; $\\dfrac{5}{6}$; $\\dfrac{5}{9}$'
            
        noidungcauhoi = ("""Tìm tất cả các phân số tối giản có tử số là $%s$, mẫu số là số tự nhiên có một chữ số lớn hơn $1$ sao cho phân số đó viết được dưới dạng số thập phân vô hạn tuần hoàn có chu kì gồm đúng $1$ chữ số.""" % tu)
        
        loigiai = ("""Gọi phân số cần tìm là $\\dfrac{%s}{m}$ với $m \\in \\mathbb{N}$, $1 < m \\le 9$ và $\\text{ƯCLN}(%s, m) = 1$, suy ra $%s$.\\\\*
Loại các trường hợp $m \\in \\{%s\\}$ vì mẫu không có ước nguyên tố khác $2$ và $5$ nên cho kết quả là số thập phân hữu hạn.\\\\*
Xét các trường hợp còn lại trong bảng sau:\\\\*
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Phân số & Dạng thập phân & Số chữ số của chu kì \\\\
\\hline
%s
\\end{tabular}
\\end{center}
Vậy các phân số tối giản thỏa mãn yêu cầu bài toán là: %s.""" % (
            tu, tu, giai_thich_mau, loai_hh, bang_rows, kq_str
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
