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


def bt_dang5_p4_b6_c8_hh6(self):
    ang_xay = random.choice([28, 30, 35])
    ang_xaz = random.choice([135, 140, 145])
    ang_yaz = ang_xaz - ang_xay
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (X) at (-3.2,0);\n'
        '\\coordinate (Y) at (-2.4,1.6);\n'
        '\\coordinate (M) at (-1.2,0.8);\n'
        '\\coordinate (H) at (1.1,1.1);\n'
        '\\coordinate (Z) at (2.1,2.1);\n'
        '\\coordinate (T) at (0.0,2.2);\n'
        '\\draw[line width=1pt, ->] (A)--(X) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (A)--(Y) node[above left] {$y$};\n'
        '\\draw[line width=1pt, ->] (A)--(Z) node[above right] {$z$};\n'
        '\\draw[line width=1pt, ->] (H)--(T) node[above left] {$t$};\n'
        '\\draw[line width=1pt] (0.9,0.9)--(0.7,1.1)--(0.9,1.3);\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (H) circle (1pt) node[below right] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Quan sát hình vẽ dưới đây, biết $M$ thuộc tia $Ay$, $H$ thuộc tia $Az$, tia $Ht$ tạo với đường thẳng $Az$ góc vuông tại $H$, $\\widehat{xAy} = %d^\\circ$, $\\widehat{xAz} = %d^\\circ$ và $\\widehat{yAz} = %d^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên góc nhọn, các góc vuông, các góc tù và các góc bẹt có trên hình vẽ.\n'
        '\\item Điểm $M$ có nằm trong góc $\\widehat{xAz}$ không? Hãy so sánh số đo hai góc $\\widehat{xAM}$ và $\\widehat{xAz}$, đồng thời sắp xếp ba góc $\\widehat{xAy}, \\widehat{yAz}, \\widehat{xAz}$ theo thứ tự tăng dần.\n'
        '\\end{enumEX}'
    ) % (ang_xay, ang_xaz, ang_yaz, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dựa vào hình vẽ và số đo đã cho:\\\\\n'
        '- Góc nhọn: $\\widehat{xAy} = %d^\\circ$;\\\\\n'
        '- Góc vuông: $\\widehat{AHt}$ và $\\widehat{tHz}$ (cùng bằng $90^\\circ$);\\\\\n'
        '- Góc tù: $\\widehat{xAz} = %d^\\circ$ và $\\widehat{yAz} = %d^\\circ$;\\\\\n'
        '- Góc bẹt: $\\widehat{AMy}$ và $\\widehat{AHz}$ (cùng bằng $180^\\circ$).\n'
        '\\item Điểm $M$ nằm trên tia $Ay$, mà tia $Ay$ nằm trong góc $\\widehat{xAz}$ nên điểm $M$ nằm trong góc $\\widehat{xAz}$.\\\\\n'
        'Vì tia $AM$ trùng với tia $Ay$ nên $\\widehat{xAM} = \\widehat{xAy} = %d^\\circ < %d^\\circ = \\widehat{xAz}$.\\\\\n'
        'Thứ tự tăng dần số đo ba góc là: $\\widehat{xAy} < \\widehat{yAz} < \\widehat{xAz}$ (vì $%d^\\circ < %d^\\circ < %d^\\circ$).\n'
        '\\end{enumEX}'
    ) % (ang_xay, ang_xaz, ang_yaz, ang_xay, ang_xaz, ang_xay, ang_yaz, ang_xaz)
    return _p4_wrap(noidungcauhoi, loigiai)
