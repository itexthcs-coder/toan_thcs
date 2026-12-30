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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang10_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    bc_10 = random.choice([12, 15, 18, 22])
    k1 = random.choice([2, 3])
    k2 = random.choice([2, 3, 4])
    ab_10 = k1 * bc_10
    cd_10 = k2 * bc_10
    ad_10 = ab_10 + bc_10 + cd_10
    ac_10 = ab_10 + bc_10
    bd_10 = bc_10 + cd_10
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    ac_d = Decimal(str(ac_10)) / Decimal('10')
    bd_d = Decimal(str(bd_10)) / Decimal('10')
    ad_d = Decimal(str(ad_10)) / Decimal('10')
    sum_parts = k1 + 1 + k2
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy bốn điểm $%s, %s, %s, %s$ theo thứ tự đó sao cho $%s%s = %s\\text{ cm}$. '
        'Biết $%s%s = %d \\cdot %s%s$ và $%s%s = %d \\cdot %s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\item Tính độ dài hai đoạn thẳng $%s%s, %s%s$ và lập bảng tổng hợp độ dài của tất cả $6$ đoạn thẳng tạo bởi hai trong bốn điểm đã cho.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, pD, _fmt_dec(ad_d), pA, pB, k1, pB, pC, pC, pD, k2, pB, pC, pB, pC, pA, pB, pC, pD, pA, pC, pB, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì bốn điểm $%s, %s, %s, %s$ thẳng hàng theo thứ tự đó nên: $%s%s + %s%s + %s%s = %s%s = %s\\text{ cm}$.\\\\\n'
        'Thay $%s%s = %d \\cdot %s%s$ và $%s%s = %d \\cdot %s%s$, ta có $%s%s$ gồm $(%d + 1 + %d) = %d$ phần bằng nhau (mỗi phần bằng $%s%s$).\\\\\n'
        'Vậy $%s%s = \\dfrac{%s}{%d} = %s\\text{ (cm)}$, suy ra $%s%s = %d \\cdot %s = %s\\text{ (cm)}$ và $%s%s = %d \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Ta có $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$ và $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Bảng tổng hợp độ dài cả $6$ đoạn thẳng:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|c|c|c|}\n'
        '\\hline\n'
        'Đoạn thẳng & $%s%s$ & $%s%s$ & $%s%s$ & $%s%s$ & $%s%s$ & $%s%s$ \\\\\n'
        '\\hline\n'
        'Độ dài ($\\text{cm}$) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, pB, pB, pC, pC, pD, pA, pD, _fmt_dec(ad_d), pA, pB, k1, pB, pC, pC, pD, k2, pB, pC, pA, pD, k1, k2, sum_parts, pB, pC, pB, pC, _fmt_dec(ad_d), sum_parts, _fmt_dec(bc_d), pA, pB, k1, _fmt_dec(bc_d), _fmt_dec(ab_d), pC, pD, k2, _fmt_dec(bc_d), _fmt_dec(cd_d), pA, pC, pA, pB, pB, pC, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(ac_d), pB, pD, pB, pC, pC, pD, _fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(bd_d), pA, pB, pB, pC, pC, pD, pA, pC, pB, pD, pA, pD, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(ac_d), _fmt_dec(bd_d), _fmt_dec(ad_d))
    return _p4_wrap(noidungcauhoi, loigiai)
