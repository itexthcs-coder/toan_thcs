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
def bt_dang18_p4_b5_c9_ds6(self):
    outcomes = ['SS', 'SN', 'NS', 'NN']
    while True:
        a = random.choice([2, 3])
        b = 1
        tu = [random.choice(outcomes) for _ in range(10)]
        qu = [random.choice(outcomes) for _ in range(10)]
        st = a * tu.count('NN') + b * (tu.count('SN') + tu.count('NS'))
        sq = a * qu.count('NN') + b * (qu.count('SN') + qu.count('NS'))
        if st != sq:
            break
    cols = ' & '.join(str(i) for i in range(1, 11))
    r_tu = ' & '.join(tu)
    r_qu = ' & '.join(qu)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nLượt & %s \\\\\n\\hline\nTú & %s \\\\\n\\hline\nQuân & %s \\\\\n'
        '\\hline\n\\end{tabular}\n\\end{center}'
    ) % (cols, r_tu, r_qu)
    win_str = '“Tú thắng” xảy ra, sự kiện “Quân thắng” không xảy ra' if st > sq else '“Quân thắng” xảy ra, sự kiện “Tú thắng” không xảy ra'
    noidungcauhoi = (
        'Tú và Quân chơi trò tung đồng thời hai đồng xu cân đối trong $10$ lượt (phân biệt đồng xu thứ nhất và đồng xu thứ hai; $S$: sấp, $N$: ngửa). '
        'Luật chơi: mỗi lượt có cả hai mặt Ngửa ($NN$) được $%d$ điểm; có một mặt Sấp và một mặt Ngửa ($SN$ hoặc $NS$) được $1$ điểm; cả hai mặt Sấp ($SS$) được $0$ điểm. Bảng kết quả $10$ lượt:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong mỗi lượt tung đồng thời hai đồng xu cân đối, hãy liệt kê tất cả các kết quả có thể xảy ra và chỉ rõ các kết quả nào mang lại điểm lớn hơn $0$ cho người chơi.\n'
        '\\item Tính tổng điểm của Tú và của Quân sau $10$ lượt chơi, từ đó cho biết trong hai sự kiện “Tú thắng” và “Quân thắng”, sự kiện nào xảy ra?\n'
        '\\item Sự kiện “Cả hai bạn có tổng điểm bằng nhau” có xảy ra trong ván chơi trên không? Vì sao một bạn không thể ghi được $%d$ điểm chỉ trong một lượt chơi?\n'
        '\\end{enumEX}'
    ) % (a, tbl, a + 2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi tung đồng thời hai đồng xu phân biệt có $4$ kết quả có thể: $(S; S)$, $(S; N)$, $(N; S)$, $(N; N)$.\\\\\n'
        'Trong đó có $3$ kết quả mang lại điểm lớn hơn $0$ là $(N; N)$ ($%d$ điểm) và $(S; N), (N; S)$ ($1$ điểm).\n'
        '\\item Đếm từ bảng kết quả:\\\\\n'
        '- Tú có $%d$ lượt $NN$ và $%d$ lượt $SN/NS$, đạt tổng điểm: $%d \\cdot %d + %d \\cdot 1 = %d$ (điểm).\\\\\n'
        '- Quân có $%d$ lượt $NN$ và $%d$ lượt $SN/NS$, đạt tổng điểm: $%d \\cdot %d + %d \\cdot 1 = %d$ (điểm).\\\\\n'
        'Vì $%d \\ne %d$ nên sự kiện %s.\n'
        '\\item Sự kiện “Cả hai bạn có tổng điểm bằng nhau” không xảy ra trong ván này (vì $%d \\ne %d$).\\\\\n'
        'Mỗi lượt tung chỉ đạt tối đa $%d$ điểm nên không bao giờ một người ghi được $%d$ điểm trong $1$ lượt.\n'
        '\\end{enumEX}'
    ) % (
        a,
        tu.count('NN'), tu.count('SN') + tu.count('NS'), tu.count('NN'), a, tu.count('SN') + tu.count('NS'), st,
        qu.count('NN'), qu.count('SN') + qu.count('NS'), qu.count('NN'), a, qu.count('SN') + qu.count('NS'), sq,
        st, sq, win_str,
        st, sq, a, a + 2
    )
    return _p4_wrap(noidungcauhoi, loigiai)
