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
def bt_dang18_p4_b3_c8_hh6(self):
    gc_10, cd_10, dist_ground_10 = random.choice([(12, 20, 16), (15, 25, 20), (18, 30, 24), (21, 35, 28), (24, 26, 10)])
    tot_10 = gc_10 + cd_10
    lamp_10 = tot_10 + random.choice([6, 8, 10])
    gc_d = Decimal(str(gc_10)) / Decimal('10')
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    tot_d = Decimal(str(tot_10)) / Decimal('10')
    lamp_d = Decimal(str(lamp_10)) / Decimal('10')
    dist_g_d = Decimal(str(dist_ground_10)) / Decimal('10')
    diff_lamp = lamp_d - tot_d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (G) at (1.5,0);\n'
        '\\coordinate (C) at (1.5,1.6);\n'
        '\\coordinate (D0) at (1.5,3.6);\n'
        '\\coordinate (D1) at (3.2,0);\n'
        '\\draw[line width=1pt] (0,0)--(4.6,0);\n'
        '\\draw[line width=1.4pt] (G)--(C);\n'
        '\\draw[line width=1.4pt] (C)--(D1);\n'
        '\\draw[line width=1pt, dashed] (C)--(D0);\n'
        '\\fill (G) circle (1.2pt) node[below] {$G$ (Gốc)};\n'
        '\\fill (C) circle (1.2pt) node[left] {$C$ (Chỗ gãy)};\n'
        '\\fill (D0) circle (1.2pt) node[above] {$D$ (Ngọn ban đầu)};\n'
        '\\fill (D1) circle (1.2pt) node[below right=1pt] {$D\'$ (Ngọn khi gãy)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Một cái cây đang mọc thẳng đứng từ gốc $G$ tới ngọn $D$ thì bị bão làm gãy tại điểm $C$ (như hình vẽ). Người ta đo được phần thân đứng còn lại $GC = %s\\text{ m}$ và phần ngọn bị gãy $CD\' = %s\\text{ m}$ (chính bằng độ dài đoạn $CD$ ban đầu).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao điểm $C$ nằm giữa gốc $G$ và ngọn $D$ trước khi gãy, từ đó tính chiều cao ban đầu $GD$ của cây (theo đơn vị $\\text{m}$ và $\\text{cm}$).\n'
        '\\item Gần đó có một cột đèn đường cao $%s\\text{ m}$ và khoảng cách đo trên mặt đất từ gốc $G$ tới vị trí chạm đất $D\'$ của ngọn cây là $%s\\text{ m}$. Hỏi trước khi bị gãy, cây thấp hơn cột đèn bao nhiêu mét, và vì sao độ dài $GD\'$ lại nhỏ hơn chiều cao ban đầu của cây?\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(gc_d), _fmt_dec(cd_d), tikz, _fmt_dec(lamp_d), _fmt_dec(dist_g_d))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trước khi bị gãy, cây mọc thẳng đứng từ gốc $G$ qua điểm $C$ lên đến ngọn $D$ nên ba điểm $G, C, D$ thẳng hàng và điểm $C$ nằm giữa $G$ và $D$.\\\\\n'
        'Chiều cao ban đầu của cây là: $GD = GC + CD = %s + %s = %s\\text{ (m)}$.\\\\\n'
        'Đổi sang xăng-ti-mét: $%s\\text{ m} = %d\\text{ cm}$.\n'
        '\\item Trước khi bị gãy, cây cao $%s\\text{ m}$ nên thấp hơn cột đèn ($%s\\text{ m}$) một khoảng là: $%s - %s = %s\\text{ (m)}$.\\\\\n'
        'Khoảng cách $GD\' = %s\\text{ m}$ nhỏ hơn chiều cao ban đầu $%s\\text{ m}$ của cây vì điểm $C$ không nằm giữa $G$ và $D\'$ (ba điểm $G, C, D\'$ không thẳng hàng nên $GD\' < GC + CD\'$).\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(gc_d), _fmt_dec(cd_d), _fmt_dec(tot_d), _fmt_dec(tot_d), tot_10 * 10, _fmt_dec(tot_d), _fmt_dec(lamp_d), _fmt_dec(lamp_d), _fmt_dec(tot_d), _fmt_dec(diff_lamp), _fmt_dec(dist_g_d), _fmt_dec(tot_d))
    return _p4_wrap(noidungcauhoi, loigiai)
