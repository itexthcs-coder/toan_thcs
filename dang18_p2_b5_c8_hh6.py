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


def bt_dang18_p2_b5_c8_hh6(self):
    # Real-world 3: Compa (Van dung 1 + H.8.47 SGK tr.59)
    L = random.choice([12, 14, 15])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.0,2.5);\n'
        '\\coordinate (A) at (0.6,0);\n'
        '\\coordinate (B) at (3.4,0);\n'
        '\\coordinate (M) at (2.0,0.8);\n'
        '\\coordinate (N) at (0.2,1.6);\n'
        '\\draw[line width=1pt] (A)--(O)--(B);\n'
        '\\draw[line width=1pt] (1.65,1.87) arc (-120:-60:0.7);\n'
        '\\fill (O) circle (1.4pt) node[above] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1.2pt) node[below right] {$B$};\n'
        '\\fill (M) circle (1.2pt) node[below] {$M$};\n'
        '\\fill (N) circle (1.2pt) node[left] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Khi mở một chiếc compa có hai chân dài $%d\\text{ cm}$ gắn khớp tại đỉnh $O$, hai chân compa $OA$ và $OB$ gợi nên hình ảnh của góc $AOB$ (như hình vẽ). Xét các vị trí $A, B, M, N$ trên hình:\\\\\n%s' % (L, tikz))
    pair1 = (
        ('\\True Khớp xoay $O$ là đỉnh của góc và hai tia $OA, OB$ chứa hai chân compa là hai cạnh của góc' % (),
         'Đúng. Theo bài học, khớp xoay ở đỉnh compa là đỉnh góc $O$ và hai nhánh compa là hai cạnh $OA, OB$ của góc $AOB$.' % ()),
        ('Độ dài hai cạnh của góc $AOB$ chỉ bằng $%d\\text{ cm}$' % L,
         'Sai. Hai cạnh của góc là hai tia $OA, OB$ kéo dài vô hạn, không phải bị giới hạn ở $%d\\text{ cm}$.' % L),
    )
    pair2 = (
        ('\\True Điểm $M$ là điểm trong của góc $AOB$, còn điểm $N$ nằm ngoài góc $AOB$' % (),
         'Đúng. Trên hình vẽ, điểm $M$ nằm bên trong phần giới hạn bởi hai nhánh compa $OA, OB$, còn $N$ nằm phía bên ngoài.' % ()),
        ('Cả hai đầu mũi $A$ và $B$ của compa đều là điểm trong của góc $AOB$' % (),
         'Sai. Đầu mũi $A$ và $B$ nằm trên hai cạnh $OA, OB$ nên không phải điểm trong của góc $AOB$.' % ()),
    )
    pair3 = (
        ('\\True Nếu mở rộng tối đa chiếc compa sao cho hai chân $OA$ và $OB$ duỗi thẳng thành một đường thẳng qua $O$ thì ta được góc bẹt $AOB$' % (),
         'Đúng. Khi hai chân compa thẳng hàng về hai phía của $O$, hai tia $OA$ và $OB$ đối nhau nên tạo thành góc bẹt $AOB$.' % ()),
        ('Khi khép chặt hai chân compa trùng khít vào nhau, hai chân compa tạo thành một góc bẹt' % (),
         'Sai. Khi hai chân trùng nhau, hai tia $OA$ và $OB$ trùng nhau, không phải hai tia đối nhau nên không tạo thành góc bẹt.' % ()),
    )
    pair4 = (
        ('\\True Trung điểm $I$ của đoạn thẳng nối hai đầu mũi $A$ và $B$ (khi compa mở như hình) luôn là một điểm trong của góc $AOB$' % (),
         'Đúng. Vì $I$ nằm giữa $A \\in OA$ và $B \\in OB$ (hai tia không đối nhau) nên $I$ nằm trong góc $AOB$.' % ()),
        ('Chỉ có điểm nằm trên đường tròn vẽ bởi compa mới là điểm trong của góc $AOB$' % (),
         'Sai. Mọi điểm nằm giữa hai tia $OA, OB$ (kể cả trong hoặc ngoài bán kính compa, trừ cạnh) đều là điểm trong của góc $AOB$.' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
