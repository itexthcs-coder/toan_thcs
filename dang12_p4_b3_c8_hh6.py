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
def bt_dang12_p4_b3_c8_hh6(self):
    k = random.choice([4, 5, 6])
    m = random.choice([2, 3, 4])
    n = k + m
    total_seg = int(sp.binomial(n, 2))
    seg_cross = k * m
    lines_out = int(sp.binomial(m, 2))
    total_lines = 1 + seg_cross + lines_out
    two_pt_seg = (k - 1) + seg_cross + lines_out
    noidungcauhoi = (
        'Cho $%d$ điểm phân biệt, trong đó có đúng $%d$ điểm thẳng hàng nằm trên đường thẳng $d$ và $%d$ điểm còn lại nằm ngoài đường thẳng $d$ (ngoài $%d$ điểm trên $d$ không có ba điểm nào khác thẳng hàng).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng số đoạn thẳng có hai đầu mút là hai trong $%d$ điểm đã cho và giải thích vì sao kết quả đó vẫn bằng $\\dfrac{%d \\cdot %d}{2}$ ngay cả khi có $%d$ điểm thẳng hàng.\n'
        '\\item Tính tổng số đường thẳng phân biệt đi qua ít nhất hai điểm trong $%d$ điểm đó, và tính số đoạn thẳng chỉ chứa đúng $2$ điểm đã cho (không có điểm nào khác nằm giữa hai đầu mút).\n'
        '\\end{enumEX}'
    ) % (n, k, m, k, n, n, n - 1, k, n)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số đoạn thẳng tạo bởi hai trong $%d$ điểm là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).\\\\\n'
        'Kết quả vẫn không đổi vì hai đoạn thẳng có hai đầu mút khác nhau luôn là hai đoạn thẳng khác nhau (ngay cả khi ba hay nhiều điểm cùng nằm trên đường thẳng $d$).\n'
        '\\item Tính số đường thẳng và số đoạn thẳng chỉ chứa đúng $2$ điểm:\n'
        '\\begin{itemize}\n'
        '\\item Số đường thẳng phân biệt gồm: $1$ đường thẳng $d$, $%d \\cdot %d = %d$ đường thẳng nối điểm trên $d$ với điểm ngoài $d$, và $\\dfrac{%d \\cdot %d}{2} = %d$ đường thẳng nối hai điểm ngoài $d$. Tổng cộng có: $1 + %d + %d = %d$ (đường thẳng).\n'
        '\\item Các đoạn thẳng chỉ chứa đúng $2$ điểm gồm: $%d - 1 = %d$ đoạn nối hai điểm kề nhau trên $d$, cùng $%d$ đoạn nối điểm trên $d$ với điểm ngoài $d$ và $%d$ đoạn nối hai điểm ngoài $d$. Tổng cộng có: $%d + %d + %d = %d$ (đoạn thẳng).\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (n, n, n - 1, total_seg, k, m, seg_cross, m, m - 1, lines_out, seg_cross, lines_out, total_lines, k, k - 1, seg_cross, lines_out, k - 1, seg_cross, lines_out, two_pt_seg)
    return _p4_wrap(noidungcauhoi, loigiai)
