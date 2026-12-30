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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang19_p2_b5_c8_hh6(self):
    # Real-world 4: Cat goc to giay A4 (HD2 SGK tr.59)
    pts = random.sample(['M', 'N', 'P', 'Q'], 4)
    pM, pN, pP, pQ = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(4.2,0)--(4.2,2.8)--(0,2.8)--cycle;\n'
        '\\coordinate (O) at (4.2,2.8);\n'
        '\\coordinate (A) at (1.8,2.8);\n'
        '\\coordinate (B) at (4.2,0.8);\n'
        '\\draw[line width=1pt, dashed] (A)--(B);\n'
        '\\fill (O) circle (1.2pt) node[above right] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (B) circle (1.2pt) node[right] {$B$};\n'
        '\\fill (3.4,2.1) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (1.1,1.6) circle (1.2pt) node[left] {$%s$};\n'
        '\\fill (3.0,1.8) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (3.0,2.8) circle (1.2pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP, pQ)
    noidungcauhoi = ('Trên một tờ giấy hình chữ nhật, người ta đánh dấu bốn điểm $%s, %s, %s, %s$ rồi dùng kéo cắt rời một góc đỉnh $O$ theo đường nét đứt đi qua hai điểm $A, B$ trên hai mép giấy (như hình vẽ). Xét góc $AOB$ của phần góc vừa cắt rời:\\\\\n%s' % (pM, pN, pP, pQ, tikz))
    pair1 = (
        ('\\True Điểm $%s$ nằm trên mảnh giấy hình tam giác vừa cắt rời và là điểm trong của góc $AOB$' % pM,
         'Đúng. Điểm $%s$ nằm bên trong tam giác $OAB$ nên nằm hoàn toàn bên trong góc $AOB$.' % pM),
        ('Điểm $%s$ nằm trên phần tờ giấy còn lại sau khi cắt bỏ góc $O$' % pM,
         'Sai. Điểm $%s$ nằm trong tam giác $OAB$ bị cắt rời.' % pM),
    )
    pair2 = (
        ('\\True Điểm $%s$ (nằm giữa $A$ và $B$ trên nét cắt) cũng là một điểm trong của góc $AOB$' % pP,
         'Đúng. Điểm $%s$ nằm trên đoạn thẳng $AB$ nối hai điểm thuộc hai cạnh $OA, OB$ (khác $A, B$) nên nằm trong góc $AOB$.' % pP),
        ('Điểm $%s$ không nằm trong góc $AOB$ vì nằm trên vết kéo cắt $AB$' % pP,
         'Sai. Đường thẳng $AB$ không phải cạnh của góc $AOB$; $%s$ nằm giữa $A, B$ nên là điểm trong của góc $AOB$.' % pP),
    )
    pair3 = (
        ('\\True Điểm $%s$ nằm ngoài góc $AOB$ của mảnh giấy' % pN,
         'Đúng. Vì điểm $%s$ nằm vượt qua mép cạnh $OA$ ra bên trái điểm $A$ nên không nằm trong phần giới hạn bởi hai tia $OA, OB$.' % pN),
        ('Điểm $%s$ là điểm trong của góc $AOB$ vì vẫn nằm trên tờ giấy ban đầu' % pN,
         'Sai. Điểm $%s$ nằm bên ngoài tia $OA$ kéo dài nên nằm ngoài góc $AOB$.' % pN),
    )
    pair4 = (
        ('\\True Điểm $%s$ (nằm giữa $O$ và $A$ trên mép giấy) không phải là điểm trong của góc $AOB$' % pQ,
         'Đúng. Điểm $%s$ nằm trên cạnh $OA$ của góc $AOB$ nên không phải điểm trong.' % pQ),
        ('Cả hai điểm $%s$ và $%s$ đều là điểm trong của góc $AOB$' % (pP, pQ),
         'Sai. Điểm $%s$ nằm trên cạnh $OA$ nên không phải điểm trong của góc $AOB$.' % pQ),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
