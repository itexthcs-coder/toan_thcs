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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang11_p3_b4_c9_ds6(self):
    x_val = random.randint(5, 14)
    b1, b2, b3 = random.randint(1, 7), random.randint(2, 8), random.randint(1, 6)
    c1, c2, c3 = random.randint(1, 6), random.randint(1, 5), random.randint(2, 7)
    # I = [3x+b1, 2x-b2, 4x+b3] -> sum I = 9x + (b1-b2+b3)
    # II = [2x+c1, x+c2, 3x-c3] -> sum II = 6x + (c1+c2-c3)
    # Diff = 3x + (b1-b2+b3 - c1-c2+c3)
    s1 = 9 * x_val + (b1 - b2 + b3)
    s2 = 6 * x_val + (c1 + c2 - c3)
    diff_d = s1 - s2
    val_c1 = 4 * x_val + b3
    val_c2 = 3 * x_val - c3
    ans = val_c1 + val_c2
    kq_str = str(ans)
    k1 = b1 - b2 + b3
    k2 = c1 + c2 - c3
    dk = k1 - k2
    dk_str = '+ %d' % dk if dk >= 0 else '- %d' % (-dk)
    noidungcauhoi = (
        'Bảng thống kê sau cho biết chiều cao hai dãy cột theo ẩn tự nhiên $x$:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ \\\\\n'
        '\\hline\n'
        'Dãy $I$ & $3x + %d$ & $2x - %d$ & $4x + %d$ \\\\\n'
        '\\hline\n'
        'Dãy $II$ & $2x + %d$ & $x + %d$ & $3x - %d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biết tổng chiều cao dãy $I$ lớn hơn tổng chiều cao dãy $II$ đúng $%d$ đơn vị. Tính tổng chiều cao của cả hai dãy tại nhóm $C$.'
    ) % (b1, b2, b3, c1, c2, c3, diff_d)
    loigiai = 'Tổng dãy $I$ trừ tổng dãy $II$ là $(9x %s %d) - (6x %s %d) = 3x %s = %d \\Rightarrow 3x = %d \\Rightarrow x = %d$.\\\\\nThay $x = %d$, tại nhóm $C$ ta có dãy $I$ bằng $4 \\cdot %d + %d = %d$ và dãy $II$ bằng $3 \\cdot %d - %d = %d$.\\\\\nTổng tại nhóm $C$ là $%d + %d = %d$. Vậy đáp án là $%d$.' % (
        '+' if k1 >= 0 else '-', abs(k1), '+' if k2 >= 0 else '-', abs(k2), dk_str, diff_d, diff_d - dk, x_val,
        x_val, x_val, b3, val_c1, x_val, c3, val_c2, val_c1, val_c2, ans, ans
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
