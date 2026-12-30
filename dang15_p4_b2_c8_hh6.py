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
def bt_dang15_p4_b2_c8_hh6(self):
    k = random.choice([4, 5, 6])
    m = random.choice([1, 2, 3])
    pts_per_ray = m + 2
    triples_d = int(sp.binomial(k, 3))
    triples_ray = int(sp.binomial(pts_per_ray, 3))
    total_triples = triples_d + k * triples_ray
    noidungcauhoi = (
        'Cho đường thẳng $d$ và điểm $O$ nằm ngoài $d$. Trên đường thẳng $d$ lấy $%d$ điểm phân biệt $A_1, A_2, \\dots, A_{%d}$. '
        'Vẽ $%d$ tia $OA_1, OA_2, \\dots, OA_{%d}$ và trên mỗi tia $OA_i$ ($i = 1, 2, \\dots, %d$) lấy thêm đúng $%d$ điểm phân biệt nằm giữa $O$ và $A_i$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng hai tia $OA_1$ và $OA_2$ có đúng một điểm chung là $O$. Hỏi hai tia $A_1O$ và $A_2O$ có điểm chung nào hay không? Giải thích.\n'
        '\\item Tính tổng số bộ ba điểm thẳng hàng (không phân biệt thứ tự) được tạo thành từ toàn bộ các điểm có mặt trên hình.\n'
        '\\end{enumEX}'
    ) % (k, k, k, k, k, m)
    if m == 1:
        extra_note = 'mỗi tia $OA_i$ có $1 + 2 = 3$ điểm ($O$, $1$ điểm giữa và $A_i$)'
    else:
        extra_note = 'mỗi tia $OA_i$ có $%d + 2 = %d$ điểm ($O$, $%d$ điểm giữa và $A_i$)' % (m, pts_per_ray, m)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai đường thẳng $OA_1$ và $OA_2$ phân biệt (vì $A_1, A_2 \\in d$, $A_1 \\ne A_2$ và $O \\notin d$) cùng đi qua $O$ nên chúng cắt nhau tại duy nhất một giao điểm là $O$.\\\\\n'
        'Tia $OA_1$ và tia $OA_2$ cùng có gốc $O$ nên $O$ là điểm chung của hai tia, và vì nằm trên hai đường thẳng cắt nhau tại $O$ nên chúng không thể có thêm điểm chung nào khác. Vậy hai tia $OA_1$ và $OA_2$ có đúng một điểm chung là $O$.\\\\\n'
        'Tương tự, tia $A_1O$ (gốc $A_1$, đi qua $O$ và kéo dài mãi về phía kia của $O$) và tia $A_2O$ (gốc $A_2$, đi qua $O$ và kéo dài mãi) đều chứa điểm $O$ và nằm trên hai đường thẳng cắt nhau tại $O$. Do đó hai tia $A_1O$ và $A_2O$ cũng có đúng một điểm chung là $O$.\n'
        '\\item Số bộ ba điểm thẳng hàng trên hình gồm:\n'
        '\\begin{itemize}\n'
        '\\item Trên đường thẳng $d$ có $%d$ điểm nên có: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba điểm thẳng hàng).\n'
        '\\item Trên %s, nên mỗi tia tạo thành $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba). Cả $%d$ tia tạo thành: $%d \\cdot %d = %d$ (bộ ba).\n'
        '\\end{itemize}\n'
        'Vậy tổng số bộ ba điểm thẳng hàng trên hình là: $%d + %d = %d$ (bộ ba).\n'
        '\\end{enumEX}'
    ) % (k, k, k - 1, k - 2, triples_d, extra_note, pts_per_ray, pts_per_ray - 1, pts_per_ray - 2, triples_ray, k, k, triples_ray, k * triples_ray, triples_d, k * triples_ray, total_triples)
    return _p4_wrap(noidungcauhoi, loigiai)
