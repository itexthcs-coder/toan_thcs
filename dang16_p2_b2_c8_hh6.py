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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang16_p2_b2_c8_hh6(self):
    eclipse = random.choice(['nhat_thuc', 'nguyet_thuc'])
    if eclipse == 'nhat_thuc':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, dashed] (0.3,1.2)--(5.8,1.2);\n'
            '\\draw[line width=1pt] (0.9,1.2) circle (0.35);\n'
            '\\fill (0.9,1.2) circle (1pt) node[below=10pt] {$M$ (Mặt Trời)};\n'
            '\\draw[line width=1pt] (3.1,1.2) circle (0.14);\n'
            '\\fill (3.1,1.2) circle (1pt) node[above=6pt] {$C$ (Mặt Trăng)};\n'
            '\\draw[line width=1pt] (5.2,1.2) circle (0.24);\n'
            '\\fill (5.2,1.2) circle (1pt) node[below=8pt] {$T$ (Trái Đất)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = ('Hiện tượng nhật thực xảy ra khi Mặt Trời (tâm $M$), Mặt Trăng (tâm $C$) và Trái Đất (tâm $T$) nằm thẳng hàng theo thứ tự mô tả như hình vẽ dưới đây.\\\\\n%s' % tikz)
        pair1 = (
            ('\\True Mặt Trăng ($C$) nằm giữa Mặt Trời ($M$) và Trái Đất ($T$)' % (),
             'Đúng. Trong hiện tượng nhật thực, Mặt Trăng đi vào khoảng giữa Mặt Trời và Trái Đất, chắn ánh sáng chiếu xuống Trái Đất.'),
            ('Trái Đất ($T$) nằm giữa Mặt Trời ($M$) và Mặt Trăng ($C$)' % (),
             'Sai. Trái Đất nằm giữa Mặt Trời và Mặt Trăng là vị trí của hiện tượng nguyệt thực; ở đây là nhật thực nên Mặt Trăng ($C$) nằm giữa $M$ và $T$.'),
        )
        pair2 = (
            ('\\True Hai điểm $M$ và $T$ nằm khác phía đối với điểm $C$' % (),
             'Đúng. Vì điểm $C$ nằm giữa $M$ và $T$ trên đường thẳng $MT$, nên $M$ và $T$ nằm khác phía đối với $C$.'),
            ('Hai điểm $M$ và $T$ nằm cùng phía đối với điểm $C$' % (),
             'Sai. Vì $C$ nằm giữa $M$ và $T$ nên $M$ và $T$ nằm khác phía đối với $C$.'),
        )
        pair3 = (
            ('\\True Tia sáng xuất phát từ $M$ đi qua $C$ (tia $MC$) và tia $MT$ là hai tia trùng nhau' % (),
             'Đúng. Cả $C$ và $T$ nằm về cùng một phía đối với $M$, nên tia $MC$ và tia $MT$ trùng nhau.'),
            ('Tia $CT$ và tia $TC$ là hai tia đối nhau' % (),
             'Sai. Hai tia $CT$ và $TC$ khác gốc ($C \\ne T$) nên không phải hai tia đối nhau.'),
        )
        pair4 = (
            ('\\True Hai tia $CM$ và $CT$ là hai tia đối nhau' % (),
             'Đúng. Điểm $C$ nằm giữa $M$ và $T$ trên một đường thẳng nên tia $CM$ và tia $CT$ là hai tia đối nhau.'),
            ('Điểm $T$ nằm cùng phía với điểm $M$ đối với điểm $C$' % (),
             'Sai. Đối với $C$, hai điểm $M$ và $T$ nằm khác phía.'),
        )
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, dashed] (0.3,1.2)--(5.8,1.2);\n'
            '\\draw[line width=1pt] (0.9,1.2) circle (0.35);\n'
            '\\fill (0.9,1.2) circle (1pt) node[below=10pt] {$M$ (Mặt Trời)};\n'
            '\\draw[line width=1pt] (3.1,1.2) circle (0.24);\n'
            '\\fill (3.1,1.2) circle (1pt) node[above=8pt] {$T$ (Trái Đất)};\n'
            '\\draw[line width=1pt] (5.2,1.2) circle (0.14);\n'
            '\\fill (5.2,1.2) circle (1pt) node[below=6pt] {$C$ (Mặt Trăng)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = ('Hiện tượng nguyệt thực xảy ra khi Mặt Trời (tâm $M$), Trái Đất (tâm $T$) và Mặt Trăng (tâm $C$) nằm thẳng hàng theo thứ tự mô tả như hình vẽ dưới đây.\\\\\n%s' % tikz)
        pair1 = (
            ('\\True Trái Đất ($T$) nằm giữa Mặt Trời ($M$) và Mặt Trăng ($C$)' % (),
             'Đúng. Trong hiện tượng nguyệt thực, Mặt Trăng đi vào vùng bóng của Trái Đất, tức là Trái Đất ($T$) nằm giữa Mặt Trời ($M$) và Mặt Trăng ($C$).'),
            ('Mặt Trăng ($C$) nằm giữa Mặt Trời ($M$) và Trái Đất ($T$)' % (),
             'Sai. Theo hình vẽ của hiện tượng nguyệt thực, Trái Đất ($T$) nằm giữa $M$ và $C$.'),
        )
        pair2 = (
            ('\\True Hai điểm $M$ và $T$ nằm cùng phía đối với điểm $C$' % (),
             'Đúng. Điểm $T$ nằm giữa $M$ và $C$, nên cả $M$ và $T$ đều nằm ở bên trái đối với $C$, tức là nằm cùng phía đối với $C$.'),
            ('Hai điểm $M$ và $C$ nằm cùng phía đối với điểm $T$' % (),
             'Sai. Vì $T$ nằm giữa $M$ và $C$ nên $M$ và $C$ nằm khác phía đối với $T$.'),
        )
        pair3 = (
            ('\\True Hai tia $TM$ và $TC$ là hai tia đối nhau' % (),
             'Đúng. Vì điểm $T$ nằm giữa $M$ và $C$ trên một đường thẳng nên hai tia $TM$ và $TC$ là hai tia đối nhau.'),
            ('Hai tia $MT$ và $TM$ trùng nhau' % (),
             'Sai. Tia $MT$ có gốc $M$, tia $TM$ có gốc $T$, khác gốc nên chúng không trùng nhau.'),
        )
        pair4 = (
            ('\\True Tia $MT$ và tia $MC$ trùng nhau' % (),
             'Đúng. Cả hai điểm $T$ và $C$ cùng nằm ở bên phải của $M$ trên đường thẳng, nên tia $MT$ và tia $MC$ trùng nhau.'),
            ('Tia $TC$ chứa điểm $M$' % (),
             'Sai. Tia $TC$ đi từ $T$ về phía $C$ (ngược hướng với $M$), nên không chứa điểm $M$.'),
        )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
