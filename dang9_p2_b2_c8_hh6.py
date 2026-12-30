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

def bt_dang9_p2_b2_c8_hh6(self):
    n = random.choice([4, 5, 6, 7])
    total_rays = 2 * n
    pair = random.choice([('x', 'y'), ('u', 'v'), ('a', 'b')])
    lx, ly = pair
    noidungcauhoi = ('Trên đường thẳng $%s%s$ lấy $%d$ điểm phân biệt $A_1, A_2, \\ldots, A_%d$ theo thứ tự đó từ phía $%s$ sang phía $%s$.' % (lx, ly, n, n, lx, ly))
    pair1 = (
        ('\\True Tổng số tia phân biệt trên đường thẳng $%s%s$ có gốc là một trong $%d$ điểm đã cho là $%d$ tia' % (lx, ly, n, total_rays),
         'Đúng. Mỗi điểm $A_i$ là gốc của $2$ tia đối nhau $A_i%s$ và $A_i%s$; các tia khác gốc thì phân biệt nhau, nên có $2 \\cdot %d = %d$ tia phân biệt.' % (lx, ly, n, total_rays)),
        ('Tổng số tia phân biệt trên đường thẳng $%s%s$ có gốc là một trong $%d$ điểm đã cho là $%d$ tia' % (lx, ly, n, n),
         'Sai. Mỗi điểm tạo thành $2$ tia đối nhau nên tổng số tia phân biệt là $2 \\cdot %d = %d$.' % (n, total_rays)),
    )
    pair2 = (
        ('\\True Có đúng $%d$ cặp tia đối nhau mà mỗi tia trong cặp có gốc là một trong $%d$ điểm đã cho' % (n, n),
         'Đúng. Tại mỗi điểm $A_i$ có duy nhất $1$ cặp tia đối nhau là $(A_i%s, A_i%s)$; hai tia đối nhau bắt buộc phải chung gốc nên với $%d$ điểm có đúng $%d$ cặp tia đối nhau.' % (lx, ly, n, n)),
        ('Có tất cả $%d$ cặp tia đối nhau có gốc là một trong $%d$ điểm đã cho' % (2 * n, n),
         'Sai. Hai tia đối nhau phải chung gốc và tạo thành đường thẳng, nên mỗi điểm chỉ cho $1$ cặp tia đối nhau; tổng cộng có $%d$ cặp.' % n),
    )
    pair3 = (
        ('\\True Các tia $A_1A_2, A_1A_3, \\ldots, A_1A_%d$ đều trùng với tia $A_1%s$' % (n, ly),
         'Đúng. Vì tất cả các điểm $A_2, A_3, \\ldots, A_%d$ nằm cùng phía (phía $%s$) đối với $A_1$ nên các tia gốc $A_1$ đi qua chúng đều trùng với tia $A_1%s$.' % (n, ly, ly)),
        ('Hai tia $A_1A_2$ và $A_2A_1$ trùng nhau' % (),
         'Sai. Tia $A_1A_2$ có gốc $A_1$ còn tia $A_2A_1$ có gốc $A_2$ nên chúng là hai tia khác nhau.'),
    )
    pair4 = (
        ('\\True Điểm $A_2$ vừa thuộc tia $A_1%s$ vừa thuộc tia $A_%d%s$' % (ly, n, lx),
         'Đúng. Điểm $A_2$ nằm giữa $A_1$ và $A_%d$, nên $A_2$ thuộc cả tia $A_1%s$ (tức $A_1A_%d$) và tia $A_%d%s$ (tức $A_%dA_1$).' % (n, ly, n, n, lx, n)),
        ('Điểm $A_2$ thuộc tia $A_1%s$' % lx,
         'Sai. Tia $A_1%s$ hướng về phía $%s$ (trái với hướng chứa $A_2, \\ldots, A_%d$), nên $A_2$ không thuộc tia $A_1%s$.' % (lx, lx, n, lx)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
