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


def bt_dang14_p3_b2_c9_ds6(self):
    k = random.choice([2, 3, 4, 5])
    # tong so bieu tuong = 20 de phan tram chia het
    n1 = random.choice([4, 5, 6])  # chiem 20%, 25%, 30%
    pct1 = n1 * 5
    n2 = random.randint(3, 6)
    n3 = random.randint(3, 6)
    n4 = 20 - n1 - n2 - n3
    a, b, c, d = n1 * k, n2 * k, n3 * k, n4 * k
    tot = 20 * k
    ans = n4
    kq_str = str(ans)
    noidungcauhoi = (
        'Bảng thống kê dưới đây cho biết số liệu của bốn nhóm $A, B, C, D$, trong đó nhóm $A$ chiếm $%d\\%%$ tổng số lượng của cả bốn nhóm:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $%d$ & ? \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Nếu vẽ biểu đồ tranh với quy ước mỗi biểu tượng ứng với $%d$ đơn vị thì hàng của nhóm $D$ cần vẽ bao nhiêu biểu tượng nguyên?'
    ) % (pct1, a, b, c, k)
    loigiai = 'Vì nhóm $A$ ($%d$) chiếm $%d\\%%$ tổng số lượng nên tổng số lượng cả bốn nhóm là: $%d : %d\\%% = %d$.\\\\\nSố lượng của nhóm $D$ là: $%d - (%d + %d + %d) = %d$.\\\\\nSố biểu tượng nguyên cần vẽ cho nhóm $D$ là: $%d : %d = %d$. Vậy đáp án là $%d$.' % (a, pct1, a, pct1, tot, tot, a, b, c, d, d, k, ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
