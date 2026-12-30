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
def bt_dang20_p4_b2_c8_hh6(self):
    k = random.choice([4, 5, 6, 7])
    m = random.choice([1, 2, 3])
    pts_per_ray = m + 2
    triples_d = int(sp.binomial(k, 3))
    triples_ray = int(sp.binomial(pts_per_ray, 3))
    total_triples = triples_d + k * triples_ray
    rays_d = 2 * (k - 1)
    rays_per_light = 2 * (pts_per_ray - 1)
    total_rays = rays_d + k * rays_per_light
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (3.0,2.5);\n'
        '\\coordinate (T1) at (0.9,0.5);\n'
        '\\coordinate (T2) at (2.3,0.5);\n'
        '\\coordinate (T3) at (3.7,0.5);\n'
        '\\coordinate (T4) at (5.1,0.5);\n'
        '\\draw[line width=1pt] (0,0.5)--(6.0,0.5) node[right] {$d$};\n'
        '\\draw[line width=1pt] (O)--(0.48,0.1);\n'
        '\\draw[line width=1pt] (O)--(2.16,0.1);\n'
        '\\draw[line width=1pt] (O)--(3.84,0.1);\n'
        '\\draw[line width=1pt] (O)--(5.52,0.1);\n'
        '\\fill (O) circle (1.2pt) node[above] {$O$};\n'
        '\\fill (T1) circle (1pt) node[above left=1pt] {$T_1$};\n'
        '\\fill (T2) circle (1pt) node[above left=1pt] {$T_2$};\n'
        '\\fill (T3) circle (1pt) node[above right=1pt] {$T_3$};\n'
        '\\fill (T4) circle (1pt) node[above right=1pt] {$T_4$};\n'
        '\\fill (1.95,1.5) circle (1pt);\n'
        '\\fill (2.65,1.5) circle (1pt);\n'
        '\\fill (3.35,1.5) circle (1pt);\n'
        '\\fill (4.05,1.5) circle (1pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Tại cổng bảo vệ $O$ của một công trường (nằm ngoài hàng rào thẳng $d$), người ta đặt đèn rọi chiếu $%d$ tia sáng thẳng đi qua $%d$ trụ rào $T_1, T_2, \\dots, T_{%d}$ trên hàng rào $d$ (hình vẽ minh họa trường hợp $4$ trụ rào và $1$ cảm biến trên mỗi tia sáng). '
        'Trên mỗi tia sáng $OT_i$ ($i = 1, 2, \\dots, %d$), người ta gắn thêm đúng $%d$ điểm cảm biến phân biệt nằm giữa $O$ và $T_i$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao hai tia $T_1O$ và $T_{%d}O$ không song song và có đúng một điểm chung là $O$.\n'
        '\\item Tính tổng số tia phân biệt đi qua ít nhất hai vị trí đã bố trí (chỉ xét các tia nằm dọc theo đường hàng rào $d$ và dọc theo $%d$ đường thẳng $OT_1, \\dots, OT_{%d}$) và tổng số bộ ba vị trí thẳng hàng trên sơ đồ.\n'
        '\\end{enumEX}'
    ) % (k, k, k, k, m, tikz, k, k, k)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai đường thẳng $T_1O$ và $T_{%d}O$ là hai đường thẳng phân biệt (vì $T_1, T_{%d} \\in d$, $T_1 \\ne T_{%d}$ và $O \\notin d$) cùng đi qua điểm $O$, nên chúng cắt nhau tại đúng một điểm là $O$ (do đó không song song).\\\\\n'
        'Theo định nghĩa tia, tia $T_1O$ xuất phát từ $T_1$ và đi qua $O$; tia $T_{%d}O$ xuất phát từ $T_{%d}$ và cũng đi qua $O$. Vì nằm trên hai đường thẳng cắt nhau tại $O$ và đều chứa $O$, nên hai tia $T_1O$ và $T_{%d}O$ có đúng một điểm chung là $O$.\n'
        '\\item Tính số tia và số bộ ba thẳng hàng:\n'
        '\\begin{itemize}\n'
        '\\item Trên hàng rào $d$ có $%d$ trụ rào thẳng hàng nên số tia phân biệt đi qua ít nhất hai trụ trên $d$ là: $2(%d - 1) = %d$ (tia).\\\\\n'
        'Trên mỗi đường thẳng $OT_i$ có $%d + 2 = %d$ vị trí thẳng hàng nên có $2(%d - 1) = %d$ (tia) đi qua ít nhất hai vị trí trên $OT_i$. Cả $%d$ đường thẳng từ $O$ cho $%d \\cdot %d = %d$ (tia).\\\\\n'
        'Tổng số tia phân biệt thỏa mãn là: $%d + %d = %d$ (tia).\n'
        '\\item Số bộ ba vị trí thẳng hàng trên $d$ là $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba); trên mỗi đường $OT_i$ là $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba).\\\\\n'
        'Tổng số bộ ba vị trí thẳng hàng trên sơ đồ là: $%d + %d \\cdot %d = %d$ (bộ ba).\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (k, k, k, k, k, k, k, k, rays_d, m, pts_per_ray, pts_per_ray, rays_per_light, k, k, rays_per_light, k * rays_per_light, rays_d, k * rays_per_light, total_rays, k, k - 1, k - 2, triples_d, pts_per_ray, pts_per_ray - 1, pts_per_ray - 2, triples_ray, triples_d, k, triples_ray, total_triples)
    return _p4_wrap(noidungcauhoi, loigiai)
