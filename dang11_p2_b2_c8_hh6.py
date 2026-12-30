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

def bt_dang11_p2_b2_c8_hh6(self):
    k = random.choice([4, 5, 6])
    d = random.choice(['d', 'a', 'm'])
    rays_d = 2 * k
    mid_pts = k - 2
    noidungcauhoi = ('Cho đường thẳng $%s$ và một điểm $O$ không nằm trên $%s$. Vẽ $%d$ tia phân biệt chung gốc $O$ lần lượt cắt đường thẳng $%s$ tại $%d$ điểm phân biệt $A_1, A_2, \\ldots, A_%d$ (theo thứ tự đó dọc theo đường thẳng $%s$).' % (d, d, k, d, k, k, d))
    pair1 = (
        ('\\True Trên đường thẳng $%s$ có tất cả $%d$ tia phân biệt có gốc là một trong các điểm $A_1, A_2, \\ldots, A_%d$' % (d, rays_d, k),
         'Đúng. Mỗi điểm trong $%d$ điểm trên $%s$ là gốc của $2$ tia đối nhau nằm trên $%s$, nên tổng cộng có $2 \\cdot %d = %d$ tia phân biệt.' % (k, d, d, k, rays_d)),
        ('Trên đường thẳng $%s$ chỉ có $%d$ tia phân biệt có gốc là một trong các điểm $A_1, A_2, \\ldots, A_%d$' % (d, k, k),
         'Sai. Mỗi điểm chia $%s$ thành $2$ tia đối nhau nên có tất cả $2 \\cdot %d = %d$ tia.' % (d, k, rays_d)),
    )
    pair2 = (
        ('\\True Có đúng $%d$ điểm nằm giữa hai điểm $A_1$ và $A_%d$' % (mid_pts, k),
         'Đúng. Theo thứ tự $A_1, A_2, \\ldots, A_%d$ trên $%s$, các điểm nằm giữa $A_1$ và $A_%d$ là $A_2, \\ldots, A_%d$, gồm $%d - 2 = %d$ điểm.' % (k, d, k, k - 1, k, mid_pts)),
        ('Có đúng $%d$ điểm nằm giữa hai điểm $A_1$ và $A_%d$' % (k - 1, k),
         'Sai. Không tính hai đầu $A_1, A_%d$, số điểm nằm giữa là $%d - 2 = %d$.' % (k, k, mid_pts)),
    )
    pair3 = (
        ('\\True Tia $OA_2$ và tia $A_1A_%d$ cắt nhau tại điểm chung duy nhất là $A_2$' % k,
         'Đúng. Vì $A_2$ thuộc tia $OA_2$ và $A_2$ nằm giữa $A_1, A_%d$ (nên $A_2$ thuộc tia $A_1A_%d$), lại có đường thẳng $OA_2$ khác $%s$, nên điểm chung duy nhất của hai tia đó là $A_2$.' % (k, k, d)),
        ('Tia $OA_1$ và tia $A_1O$ là hai tia đối nhau' % (),
         'Sai. Tia $OA_1$ có gốc $O$, tia $A_1O$ có gốc $A_1$, khác gốc nên không đối nhau.'),
    )
    pair4 = (
        ('\\True Hai tia $A_2A_1$ và $A_2A_%d$ là hai tia đối nhau' % k,
         'Đúng. Vì $A_2$ nằm giữa $A_1$ và $A_%d$ trên đường thẳng $%s$ nên hai tia $A_2A_1$ và $A_2A_%d$ đối nhau.' % (k, d, k)),
        ('Hai tia $OA_1$ và $OA_%d$ là hai tia trùng nhau' % k,
         'Sai. Các điểm $A_1, A_2, \\ldots, A_%d$ phân biệt trên $%s$ và $O \\notin %s$, nên các tia $OA_1$ và $OA_%d$ phân biệt.' % (k, d, d, k)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
