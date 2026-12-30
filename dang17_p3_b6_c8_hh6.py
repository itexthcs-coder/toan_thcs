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


def bt_dang17_p3_b6_c8_hh6(self):
    wall_ang = random.choice([12, 15, 18, 22, 25])
    ground_ang = 90 - wall_ang
    diff = abs(ground_ang - 75)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (O) at (1.3,0);\n'
        '\\coordinate (X) at (2.4,0);\n'
        '\\coordinate (T) at (0,3.2);\n'
        '\\coordinate (Y) at (0,2.7);\n'
        '\\draw[line width=1pt] (H)--(X);\n'
        '\\draw[line width=1pt] (H)--(T);\n'
        '\\draw[line width=1pt] (0,0.28)--(0.28,0.28)--(0.28,0);\n'
        '\\draw[line width=1pt] (O)--(Y);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\fill (Y) circle (1pt) node[left] {$A$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    ask = random.choice(['ground', 'safe_diff'])
    if ask == 'ground':
        ans = ground_ang
        ask_txt = 'góc nghiêng $\\widehat{HOA}$ giữa thang và mặt đất bằng bao nhiêu độ'
        lg_end = 'Vậy $\\widehat{HOA} = %d^\\circ$ (đáp án: $%d$).' % (ground_ang, ground_ang)
    else:
        ans = diff if diff > 0 else 0
        ask_txt = 'góc nghiêng $\\widehat{HOA}$ chênh lệch bao nhiêu độ so với mức chuẩn an toàn $75^\\circ$'
        lg_end = 'Độ chênh lệch so với $75^\\circ$ là: $|%d^\\circ - 75^\\circ| = %d^\\circ$ (đáp án: $%d$).' % (ground_ang, ans, ans)
    noidungcauhoi = ('Một chiếc thang dài $OA$ tựa vào bức tường thẳng đứng $HA$ (tường vuông góc mặt đất tại $H$ như hình vẽ). Dùng thước đo góc đo được góc hợp bởi thang và tường tại $A$ là $\\widehat{HAO} = %d^\\circ$; biết tổng hai góc nhọn $\\widehat{HAO} + \\widehat{HOA} = 90^\\circ$. Hỏi %s?\\\\\n%s' % (wall_ang, ask_txt, tikz))
    kq_str = str(ans)
    loigiai = ('Vì tường vuông góc mặt đất nên $\\widehat{HAO} + \\widehat{HOA} = 90^\\circ$.\\\\\nSuy ra góc nghiêng giữa thang và mặt đất là: $\\widehat{HOA} = 90^\\circ - %d^\\circ = %d^\\circ$.\\\\\n%s' % (wall_ang, ground_ang, lg_end))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
