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
def bt_dang6_p3_b3_c8_hh6(self):
    cfg = random.choice([1, 2])
    unit_10 = random.choice([4, 5, 6, 7])
    unit_d = Decimal(str(unit_10)) / Decimal('10')
    if cfg == 1:
        # Step path with 12 unit edges
        n_edges = 12
        tot_d = Decimal(str(n_edges)) * unit_d
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, line width=0.5pt] (0,0) grid (4.0,3.2);\n'
            '\\draw[line width=1.6pt] (0.8,0.8)--(3.2,0.8)--(3.2,2.4)--(2.4,2.4)--(2.4,1.6)--(1.6,1.6)--(1.6,2.4)--(0.8,2.4)--cycle;\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
    else:
        # Path with 10 unit edges
        n_edges = 10
        tot_d = Decimal(str(n_edges)) * unit_d
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, line width=0.5pt] (0,0) grid (4.0,3.2);\n'
            '\\draw[line width=1.6pt] (0.8,0.8)--(3.2,0.8)--(3.2,1.6)--(2.4,1.6)--(2.4,2.4)--(0.8,2.4)--cycle;\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
    kq_str = _fmt_dec(tot_d)
    noidungcauhoi = (
        'Quan sát đường nét đậm vẽ trên lưới ô vuông dưới đây, biết độ dài cạnh mỗi ô vuông nhỏ bằng $%s\\text{ cm}$. '
        'Tính tổng độ dài của các đoạn thẳng tạo thành đường nét đậm đó (đơn vị: $\\text{cm}$).\\\\\n%s'
    ) % (_fmt_dec(unit_d), tikz)
    loigiai = (
        'Đếm dọc theo chu vi đường nét đậm trên lưới ô vuông, ta thấy đường nét đậm gồm tất cả $%d$ cạnh ô vuông nhỏ nối tiếp nhau.\\\\\n'
        'Vậy tổng độ dài của đường nét đậm là: $%d \\cdot %s = %s\\text{ (cm)}$.'
    ) % (n_edges, n_edges, _fmt_dec(unit_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
