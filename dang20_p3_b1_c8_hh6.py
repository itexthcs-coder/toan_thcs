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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang20_p3_b1_c8_hh6(self):
    k = random.choice([1, 2, 3, 4, 5])
    t = random.choice([1, 2])
    par_total = 2 + k
    cut_total = 2 + t
    c_cut = int(sp.binomial(cut_total, 2))
    ans = par_total * cut_total + c_cut
    kq_str = str(ans)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.2,2.2);\n'
        '\\coordinate (B) at (1.4,1.0);\n'
        '\\coordinate (C) at (4.0,2.2);\n'
        '\\coordinate (D) at (5.0,1.0);\n'
        '\\coordinate (E) at (3.0,3.4);\n'
        '\\draw[line width=1pt] (0.4,2.2)--(5.8,2.2) node[right] {$a$};\n'
        '\\draw[line width=1pt] (0.4,1.0)--(5.8,1.0) node[right] {$b$};\n'
        '\\draw[line width=1pt] (1.0,0.4)--(3.4,4.0) node[above right] {$c$};\n'
        '\\draw[line width=1pt] (2.5,4.0)--(5.5,0.4) node[below right] {$d$};\n'
        '\\fill (A) circle (1.2pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1.2pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1.2pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1.2pt) node[above right] {$D$};\n'
        '\\fill (E) circle (1.2pt) node[right=2pt] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một công viên hiện có $4$ lối đi thẳng gồm hai lối đi song song $a // b$ và hai lối đi $c, d$ cắt nhau tại $E$ (cùng cắt $a, b$ tạo thành $5$ giao điểm $A, B, C, D, E$ như hình vẽ). Người ta dự định xây thêm $%d$ lối đi thẳng mới song song với $a$ và $b$, đồng thời xây thêm $%d$ lối đi thẳng mới không song song với các lối đi đã có và cắt tất cả các lối đi khác sao cho không có ba lối đi nào cùng đi qua một điểm. Hỏi sau khi xây xong, toàn công viên có tất cả bao nhiêu giao điểm giữa các lối đi?\\\\\n%s' % (k, t, tikz))
    loigiai = (
        'Sau khi xây thêm, toàn công viên có hai nhóm lối đi:\\\\\n'
        '- Nhóm các lối đi song song với $a$ và $b$ gồm: $2 + %d = %d$ (lối đi), chúng không cắt nhau ($0$ giao điểm).\\\\\n'
        '- Nhóm các lối đi còn lại gồm $c, d$ và $%d$ lối đi mới là $2 + %d = %d$ (lối đi) đôi một cắt nhau và không có ba lối đi nào đồng quy, tạo với nhau $\\dfrac{%d \\cdot %d}{2} = %d$ (giao điểm).\\\\\n'
        'Ngoài ra, mỗi lối đi trong $%d$ lối đi thuộc nhóm sau cắt tất cả $%d$ lối đi song song của nhóm đầu nên tạo thêm $%d \\cdot %d = %d$ (giao điểm).\\\\\n'
        'Vậy tổng số giao điểm của toàn công viên sau khi xây xong là: $%d + %d = %d$ (giao điểm).'
    ) % (k, par_total, t, t, cut_total, cut_total, cut_total - 1, c_cut, cut_total, par_total, par_total, cut_total, par_total * cut_total, par_total * cut_total, c_cut, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
