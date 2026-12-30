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


def bt_dang19_p3_b4_c8_hh6(self):
    # Real-world 4: Vong quay mat troi -> cho H_max va H_O, tinh do cao cabin tai trung diem OB
    h_min = random.choice([4, 6, 8, 10])
    R = random.choice([24, 26, 28, 30, 32, 34])
    h_axis = h_min + R
    h_max = h_axis + R
    # Check midpoint K of OB: height = (h_axis + h_min)/2
    h_k = Decimal(str(h_axis + h_min)) / Decimal('2')
    kq_str = _fmt_dec(h_k)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.6) circle (1.2);\n'
        '\\fill (0,1.6) circle (1.4pt) node[right=2pt] {$O$};\n'
        '\\fill (0,2.8) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (0,0.4) circle (1.2pt) node[above right=1pt] {$B$};\n'
        '\\draw[line width=1pt] (-1.4,0)--(1.6,0);\n'
        '\\draw[line width=1pt, dashed] (0,2.8)--(0,0);\n'
        '\\draw[line width=1pt] (-0.5,0)--(0,1.6)--(0.5,0);\n'
        '\\node[below] at (0,-0.05) {Mặt đất};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một vòng quay mặt trời (như hình vẽ) có điểm cao nhất $A$ ở độ cao $%d\\text{ m}$ so với mặt đất và trục quay $O$ (là trung điểm của đoạn thẳng đứng $AB$) ở độ cao $%d\\text{ m}$ so với mặt đất.\\\n%sMột điểm gắn cảm biến $K$ đặt tại đúng trung điểm của đoạn thẳng $OB$. Tính độ cao của điểm $K$ so với mặt đất (đơn vị: mét).' % (h_max, h_axis, tikz))
    loigiai = ('Khoảng cách từ điểm cao nhất $A$ đến trục quay $O$ là: $OA = %d - %d = %d\\text{ (m)}$.\\\nVì $O$ là trung điểm của đoạn $AB$ nên $OB = OA = %d\\text{ m}$.\\\nĐộ cao của điểm thấp nhất $B$ so với mặt đất là: $%d - %d = %d\\text{ (m)}$.\\\nVì $K$ là trung điểm của $OB$ nên $KB = \\dfrac{%d}{2} = %s\\text{ (m)}$.\\\nVậy độ cao của điểm $K$ so với mặt đất là: $%d + %s = %s\\text{ (m)}$.' % (h_max, h_axis, R, R, h_axis, R, h_min, R, _fmt_dec(Decimal(str(R)) / Decimal('2')), h_min, _fmt_dec(Decimal(str(R)) / Decimal('2')), kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
