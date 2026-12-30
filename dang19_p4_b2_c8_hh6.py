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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang19_p4_b2_c8_hh6(self):
    a = random.choice([4, 5, 6])
    b = random.choice([4, 5, 6, 7])
    total_oneway = a * b
    total_twoway = 2 * total_oneway
    total_stations = a + b + 1
    rays_two_pts = 2 * (total_stations - 1)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (W2) at (0.8,0);\n'
        '\\coordinate (W1) at (2.0,0);\n'
        '\\coordinate (O) at (3.2,0);\n'
        '\\coordinate (E1) at (4.4,0);\n'
        '\\coordinate (E2) at (5.6,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
        '\\fill (W2) circle (1pt) node[below] {$W_2$};\n'
        '\\fill (W1) circle (1pt) node[below] {$W_1$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (E1) circle (1pt) node[below] {$E_1$};\n'
        '\\fill (E2) circle (1pt) node[below] {$E_2$};\n'
        '\\node[left] at (0,0) {$x$ (Tây)};\n'
        '\\node[right] at (6.4,0) {$y$ (Đông)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Một đại lộ thẳng $xy$ đi qua trạm trung chuyển trung tâm $O$ theo hai hướng ngược nhau: hướng Tây (tia $Ox$) có $%d$ trạm xe buýt $W_1, W_2, \\dots, W_{%d}$ xếp theo thứ tự xa dần $O$, và hướng Đông (tia $Oy$) có $%d$ trạm xe buýt $E_1, E_2, \\dots, E_{%d}$ xếp theo thứ tự xa dần $O$ (hình vẽ minh họa).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Một xe buýt xuất phát từ trạm $W_1$ đi thẳng qua trạm $O$ tới các trạm hướng Đông. Nêu tên $3$ cách gọi khác nhau của tia biểu diễn hướng chuyển động từ $W_1$ đi hết các trạm hướng Đông và cho biết hai tia $W_1W_{%d}$ và $W_1E_1$ có quan hệ gì.\n'
        '\\item Tính tổng số lộ trình hai chiều (có phân biệt trạm đi và trạm đến, đều khác $O$) mà xe buýt chạy qua trạm trung tâm $O$, và tính tổng số tia phân biệt dọc đại lộ $xy$ xuất phát từ một trạm và đi qua ít nhất một trạm khác (tính cả trạm $O$).\n'
        '\\end{enumEX}'
    ) % (a, a, b, b, tikz, a)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì trạm $W_1$ nằm về phía Tây (bên trái $O$), còn $O$ và tất cả các trạm $E_1, \\dots, E_{%d}$ nằm về phía Đông của $W_1$, nên các tên gọi khác nhau của tia hướng từ $W_1$ đi hết nhánh Đông là: tia $W_1O$, tia $W_1E_1$, tia $W_1E_2$ (hoặc tia $W_1y$).\\\\\n'
        'Vì trạm $W_1$ nằm giữa $W_{%d}$ và $E_1$ trên đại lộ thẳng $xy$, nên hai tia $W_1W_{%d}$ và $W_1E_1$ là hai tia đối nhau.\n'
        '\\item Số lộ trình một chiều từ nhánh Tây sang nhánh Đông đi qua $O$ là $%d \\cdot %d = %d$ (lộ trình); tương tự chiều từ Đông sang Tây có $%d$ (lộ trình). Vậy tổng số lộ trình (có phân biệt trạm đi, trạm đến) qua $O$ là: $2 \\cdot %d = %d$ (lộ trình).\\\\\n'
        'Tổng số trạm trên đại lộ (tính cả trạm $O$) là: $%d + %d + 1 = %d$ (trạm).\\\\\n'
        'Mỗi trạm ở giữa ($%d$ trạm) có $2$ tia đối nhau đi qua ít nhất $1$ trạm khác; $2$ trạm đầu mút ($W_{%d}$ và $E_{%d}$) mỗi trạm chỉ có $1$ tia hướng vào trong tuyến đi qua các trạm khác.\\\\\n'
        'Vậy tổng số tia thỏa mãn là: $2(%d - 1) = %d$ (tia).\n'
        '\\end{enumEX}'
    ) % (b, a, a, a, b, total_oneway, total_oneway, total_oneway, total_twoway, a, b, total_stations, total_stations - 2, a, b, total_stations, rays_two_pts)
    return _p4_wrap(noidungcauhoi, loigiai)
