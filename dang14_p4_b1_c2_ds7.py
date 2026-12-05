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

def bt_dang14_p4_b1_c2_ds7(self):
    # Dạng 14: Tìm số nguyên n để biểu thức đại số nhận giá trị là số thập phân hữu hạn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_val = random.choice([2, 4, 8])
        a = random.choice([2, 4])
        c = 1
        b = a * c + k_val
        uoc_duong = [d for d in range(1, k_val + 1) if k_val % d == 0]
        tat_ca_uoc = [-d for d in reversed(uoc_duong)] + uoc_duong
        nghiem_n = []
        for u in tat_ca_uoc:
            if (u - 1) % a == 0:
                nghiem_n.append((u - 1) // a)
        nghiem_n.sort()
        nghiem_str = '; '.join(str(v) for v in nghiem_n)
        uoc_str = '; '.join(str(v) for v in tat_ca_uoc)
        
        noidungcauhoi = ("""Tìm tất cả các số nguyên $n$ sao cho biểu thức $A = \\dfrac{%sn + %s}{%sn + 1}$ có giá trị viết được dưới dạng số thập phân hữu hạn.""" % (a, b, a))
        
        loigiai = ("""Với $n \\in \\mathbb{Z}$, ta tách biểu thức $A$ như sau:\\\\*
$$A = \\dfrac{%sn + %s}{%sn + 1} = \\dfrac{(%sn + 1) + %s}{%sn + 1} = 1 + \\dfrac{%s}{%sn + 1}$$
Để $A$ viết được dưới dạng số thập phân hữu hạn thì phân số $\\dfrac{%s}{%sn + 1}$ phải viết được dưới dạng số thập phân hữu hạn.\\\\*
Nhận xét:
\\begin{itemize}
\\item Với mọi số nguyên $n$, mẫu số $%sn + 1$ luôn là số lẻ nên không có ước nguyên tố là $2$.
\\item Mặt khác, tử số $%s$ không chia hết cho $5$ nên sau khi rút gọn phân số $\\dfrac{%s}{%sn + 1}$ về tối giản, mẫu số cũng không thể có ước nguyên tố là $5$.
\\end{itemize}
Suy ra mẫu số sau khi rút gọn không có ước nguyên tố nào (kể cả $2$ và $5$), tức là mẫu tối giản phải bằng $1$.\\\\*
Điều này có nghĩa là $\\dfrac{%s}{%sn + 1}$ là một số nguyên, hay $%sn + 1 \\in \\text{Ư}(%s) = \\{%s\\}$.\\\\*
Lập bảng tìm giá trị nguyên của $n$:\\\\*
\\begin{center}
\\begin{tabular}{|c|""" + "c|" * len(tat_ca_uoc) + """}
\\hline
$%sn + 1$ & """ + " & ".join("$%s$" % u for u in tat_ca_uoc) + """ \\\\
\\hline
$n$ & """ + " & ".join("$%s$" % ((u - 1) // a) if (u - 1) % a == 0 else "Loại" for u in tat_ca_uoc) + """ \\\\
\\hline
\\end{tabular}
\\end{center}
Vậy các số nguyên $n$ cần tìm là: $n \\in \\{%s\\}$.""" ) % (
            a, b, a, a, k_val, a, k_val, a,
            k_val, a, a, k_val, k_val, a,
            k_val, a, a, k_val, uoc_str,
            a, nghiem_str
        )
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
