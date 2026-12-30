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


def bt_dang17_p3_b5_c8_hh6(self):
    # Real-world 2: Cau thu A dung truoc day n coc tieu thang hang B1..Bn tren duong bien ngang
    n = random.choice([4, 5, 6, 7])
    tot = n * (n - 1) // 2
    kq_str = str(tot)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.4,0);\n'
        '\\draw[line width=1pt] (0,2.4)--(5.2,2.4);\n'
        '\\foreach \\x/\\lbl in {0.8/B_1, 2.0/B_2, 3.2/B_3, 4.4/B_4} {\n'
        '  \\draw[line width=1pt, dashed, ->] (A)--(\\x,2.4);\n'
        '  \\fill (\\x,2.4) circle (1.2pt) node[above] {$\\lbl$};\n'
        '}\n'
        '\\fill (A) circle (1.3pt) node[below] {$A$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Trên sân tập bóng đá, huấn luyện viên đặt $%d$ cọc tiêu $B_1, B_2, \\ldots, B_%d$ thẳng hàng dọc theo đường biên ngang và yêu cầu cầu thủ $A$ (đứng bên ngoài đường biên) tập ngắm sút theo các tia $AB_1, AB_2, \\ldots, AB_%d$ (minh họa trường hợp $4$ cọc tiêu như hình vẽ).\\\\\n%sCó tất cả bao nhiêu góc sút đỉnh $A$ có hai cạnh là hai trong $%d$ tia ngắm nói trên?' % (n, n, n, tikz, n))
    loigiai = ('Mỗi cặp $2$ tia trong $%d$ tia ngắm xuất phát từ $A$ (không có hai tia nào đối nhau) tạo thành một góc đỉnh $A$.\\\\\nVậy số góc sút đỉnh $A$ tạo thành là: $\\dfrac{%d \\cdot (%d - 1)}{2} = \\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (n, n, n, n, n - 1, tot))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
