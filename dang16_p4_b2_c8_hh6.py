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
def bt_dang16_p4_b2_c8_hh6(self):
    k = random.choice([2, 3, 4, 5])
    pts_per_ray = k + 3
    per_ray_triples = int(sp.binomial(pts_per_ray, 3))
    total_triples = 2 * per_ray_triples
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (N) at (0.6,1.6);\n'
        '\\coordinate (Q1) at (2.4,2.1);\n'
        '\\coordinate (B1) at (4.8,2.77);\n'
        '\\coordinate (Q2) at (2.4,1.1);\n'
        '\\coordinate (B2) at (4.8,0.43);\n'
        '\\draw[line width=1pt] (4.8,0)--(4.8,3.2) node[above] {Tường};\n'
        '\\draw[line width=1pt, dashed] (N)--(B1);\n'
        '\\draw[line width=1pt, dashed] (N)--(B2);\n'
        '\\draw[line width=1pt] (2.4,3.1)--(Q1);\n'
        '\\draw[line width=1pt] (2.4,3.1)--(Q2);\n'
        '\\fill (N) circle (1.2pt) node[left] {$N$ (Nến)};\n'
        '\\fill (Q1) circle (2.2pt) node[above left] {$Q_1$};\n'
        '\\fill (Q2) circle (2.2pt) node[below left] {$Q_2$};\n'
        '\\fill (B1) circle (1.5pt) node[right] {$B_1$};\n'
        '\\fill (B2) circle (1.5pt) node[right] {$B_2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Trong một thí nghiệm quang học (như hình vẽ), người ta đặt một ngọn nến tại vị trí $N$ ở bên trái, hai quả lắc nhỏ tại $Q_1, Q_2$ ở khoảng giữa và quan sát bóng của hai quả lắc in trên bức tường thẳng đứng bên phải tại $B_1, B_2$ (biết tia sáng từ $N$ truyền thẳng qua $Q_1$ tới $B_1$, và qua $Q_2$ tới $B_2$).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu nhận xét về vị trí của quả lắc $Q_1$ đối với ngọn nến $N$ và bóng $B_1$ (về quan hệ nằm giữa, cùng phía, khác phía). Hai tia $Q_1N$ và $Q_1B_1$ có quan hệ gì?\n'
        '\\item Để thu hẹp chùm sáng, trên mỗi tia sáng từ $N$ tới tường, người ta đặt thêm đúng $%d$ màn chắn có lỗ nhỏ thẳng hàng nằm giữa $N$ và bóng trên tường (không trùng $Q_1, Q_2$). Tính tổng số bộ ba vị trí thẳng hàng trên hai tia sáng (tính cả $N$, hai quả lắc, hai bóng trên tường và các lỗ màn chắn; biết ngoài hai tia sáng đó không có ba vị trí nào khác thẳng hàng).\n'
        '\\end{enumEX}'
    ) % (tikz, k)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì tia sáng truyền thẳng từ ngọn nến $N$ qua quả lắc $Q_1$ tới bóng $B_1$ trên tường, nên ba điểm $N, Q_1, B_1$ thẳng hàng với thứ tự đó:\\\\\n'
        '- Quả lắc $Q_1$ nằm giữa ngọn nến $N$ và bóng $B_1$.\\\\\n'
        '- Hai điểm $N$ và $B_1$ nằm khác phía đối với quả lắc $Q_1$; hai điểm $Q_1$ và $B_1$ nằm cùng phía đối với $N$.\\\\\n'
        'Vì $Q_1$ nằm giữa $N$ và $B_1$ trên cùng một đường thẳng nên hai tia $Q_1N$ và $Q_1B_1$ là hai tia đối nhau.\n'
        '\\item Trên mỗi tia sáng có $3$ vị trí ban đầu ($N$, $Q_i$, $B_i$) và thêm $%d$ lỗ màn chắn, nên tổng cộng có $3 + %d = %d$ vị trí thẳng hàng.\\\\\n'
        'Số bộ ba vị trí thẳng hàng trên mỗi tia sáng là: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba).\\\\\n'
        'Vậy trên cả hai tia sáng có tất cả: $2 \\cdot %d = %d$ (bộ ba).\n'
        '\\end{enumEX}'
    ) % (k, k, pts_per_ray, pts_per_ray, pts_per_ray - 1, pts_per_ray - 2, per_ray_triples, per_ray_triples, total_triples)
    return _p4_wrap(noidungcauhoi, loigiai)
