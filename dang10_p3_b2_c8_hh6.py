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
def bt_dang10_p3_b2_c8_hh6(self):
    k = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
    per_ray = k + 1
    per_diag = per_ray * per_ray
    ans = 2 * per_diag
    kq_str = str(ans)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.8,0);\n'
        '\\coordinate (A) at (1.2,2.2);\n'
        '\\coordinate (D) at (5.0,2.2);\n'
        '\\coordinate (O) at (2.5,1.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(D);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (O) circle (1pt) node[above=3pt] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Cho hình bình hành $ABCD$ có điểm $O$ vừa nằm giữa $A$ và $C$, vừa nằm giữa $B$ và $D$ (như hình vẽ). '
        'Trên mỗi tia $OA, OB, OC, OD$, người ta lấy thêm đúng $%d$ điểm phân biệt khác các điểm $O, A, B, C, D$. '
        'Hỏi trong tất cả các điểm có mặt trên hình (trừ $O$), có tất cả bao nhiêu cặp hai điểm phân biệt mà điểm $O$ nằm giữa hai điểm đó?\\\\\n%s'
    ) % (k, tikz)
    loigiai = (
        'Vì $O$ vừa nằm giữa $A$ và $C$, vừa nằm giữa $B$ và $D$ nên $OA, OC$ là hai tia đối nhau và $OB, OD$ là hai tia đối nhau.\\\\\n'
        '- Trên tia $OA$ có $1 + %d = %d$ điểm (gồm $A$ và $%d$ điểm mới), trên tia đối $OC$ cũng có $%d$ điểm khác $O$. Số cặp hai điểm mà $O$ nằm giữa trên đường thẳng $AC$ là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        '- Tương tự, trên hai tia đối nhau $OB$ và $OD$, số cặp hai điểm mà $O$ nằm giữa trên đường thẳng $BD$ là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        'Vì hai đường thẳng $AC$ và $BD$ cắt nhau tại $O$ nên không có điểm nào trên $AC$ (khác $O$) nằm thẳng hàng với $O$ và một điểm trên $BD$ (khác $O$).\\\\\n'
        'Vậy tổng số cặp hai điểm thỏa mãn là: $%d + %d = %d$ (cặp).'
    ) % (k, per_ray, k, per_ray, per_ray, per_ray, per_diag, per_ray, per_ray, per_diag, per_diag, per_diag, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
