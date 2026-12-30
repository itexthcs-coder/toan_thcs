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


def bt_dang18_p3_b5_c8_hh6(self):
    # Real-world 3: Cat goc to giay A4 (HD2 SGK tr.59) - dem diem trong cua goc cat roi
    m = random.choice([3, 4, 5, 6])
    p = random.choice([2, 3, 4])
    q = random.choice([2, 3, 4])
    r = random.choice([4, 5, 6])
    ans = m + p
    kq_str = str(ans)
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
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Trên một tờ giấy hình chữ nhật, bạn An đánh dấu một số điểm rồi dùng kéo cắt rời góc đỉnh $O$ theo đường thẳng nét đứt đi qua hai điểm $A, B$ trên hai mép giấy (như hình vẽ).\\\\\n%sTrong số các điểm đã đánh dấu (không tính $O, A, B$), có $%d$ điểm nằm hoàn toàn bên trong mảnh tam giác $OAB$ bị cắt rời; $%d$ điểm nằm giữa $A$ và $B$ trên nét cắt; $%d$ điểm nằm giữa trên hai cạnh $OA, OB$; và $%d$ điểm nằm ở phần tờ giấy lớn còn lại (phía ngoài tam giác $OAB$). Hỏi có tất cả bao nhiêu điểm trong số đó là điểm trong của góc $AOB$?' % (tikz, m, p, q, r))
    loigiai = ('- Các điểm nằm trên hai cạnh $OA, OB$ ($%d$ điểm) và các điểm nằm bên ngoài hai cạnh trên phần tờ giấy còn lại ($%d$ điểm) đều không phải là điểm trong của góc $AOB$.\\\\\n- Cả $%d$ điểm nằm trong tam giác $OAB$ và $%d$ điểm nằm giữa $A, B$ trên nét cắt đều nằm trong phần giới hạn bởi hai tia $OA, OB$ nên đều là điểm trong của góc $AOB$.\\\\\nVậy tổng số điểm trong của góc $AOB$ là: $%d + %d = %d$ (điểm).' % (q, r, m, p, m, p, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
