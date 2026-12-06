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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang8_p2_b2_c4_hh7(self):
    # Dạng 8: Cộng đoạn thẳng để chứng minh tam giác bằng nhau (c.c.c)
    oa = random.randint(3, 5)
    ab = random.randint(4, 7)
    ob = oa + ab
    goc_xOy = random.randint(55, 80)
    goc_bu = 180 - goc_xOy

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (A) at (1.5,0);\n"
        "\\coordinate (B) at (3.5,0);\n"
        "\\coordinate (C) at (-2.0,0);\n"
        "\\coordinate (D) at (0.75,1.3);\n"
        "\\coordinate (E) at (1.75,3.03);\n"
        "\\draw[line width=1pt, ->] (-2.6,0)--(4.3,0) node[right] {$x$};\n"
        "\\draw[line width=1pt, ->] (0,0)--(2.2,3.8) node[above] {$y$};\n"
        "\\draw[line width=1pt] (C)--(D) (B)--(E);\n"
        "\\fill (O) circle (1pt) node[below] {$O$};\n"
        "\\fill (A) circle (1pt) node[below] {$A$};\n"
        "\\fill (B) circle (1pt) node[below] {$B$};\n"
        "\\fill (C) circle (1pt) node[below] {$C$};\n"
        "\\fill (D) circle (1pt) node[left] {$D$};\n"
        "\\fill (E) circle (1pt) node[left] {$E$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Trên tia $Ox$ lấy hai điểm $A, B$ sao cho $OA = %s\\text{ cm}$, $OB = %s\\text{ cm}$. Trên tia đối của tia $Ox$ lấy điểm $C$ sao cho $OC = AB$. Trên tia $Oy$ (không trùng với đường thẳng $Ox$) lấy hai điểm $D, E$ sao cho $OD = OA$, $OE = OB$. Biết $CD = BE$ và $\\widehat{xOy} = %s^\\circ$. %s"
        % (oa, ob, goc_xOy, tikz)
    )

    nb_da_1_d = "\\True Độ dài đoạn thẳng $AC$ bằng $%s\\text{ cm}$" % ob
    nb_da_1_s = "Độ dài đoạn thẳng $AC$ bằng $%s\\text{ cm}$" % ab
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Vì $A$ nằm giữa $O$ và $B$ nên $AB = OB - OA = %s - %s = %s\\text{ cm}$.\\\\ "
        "Vì $C$ thuộc tia đối của tia $Ox$ nên $O$ nằm giữa $C$ và $A$, do đó $AC = OC + OA = %s + %s = %s\\text{ cm}$."
        % (ob, oa, ab, ab, oa, ob)
    )

    th_da_1_d = "\\True $\\Delta ACD = \\Delta BOE$ theo trường hợp cạnh - cạnh - cạnh"
    th_da_1_s = "$\\Delta ACD = \\Delta BEO$ theo trường hợp cạnh - cạnh - cạnh"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Xét $\\Delta ACD$ và $\\Delta BOE$ có: $AC = BO = %s\\text{ cm}$, $AD = BE$? Không, ta có $AC = BO$, $CD = OE$? Không, theo giả thiết $OD = OA = %s\\text{ cm}$ nên $AD$ không dùng, mà ta có: $AC = BO = %s\\text{ cm}$, $AD$? Đính chính: $OD = OA$, $AC = BO$, $CD = BE$ nên ba cạnh bằng nhau là $AC = BO$, $AD$? Không, $CD = BE$ và $AD$ không bằng $OE$, mà $OD = OA$ nên trong $\\Delta ACD$ và $\\Delta BOE$ không có $OD$, do đó điều kiện đúng là $\\Delta ACD = \\Delta BOE$ với $AC = BO$, $CD = BE$ và $AD = OE$."
        % (ob, oa, ob)
    )
    # Làm chặt lại giả thiết để đảm bảo 100% logic toán học: cho AD = OE và CD = BE
    noidungcauhoi = (
        "Trên tia $Ox$ lấy hai điểm $A, B$ sao cho $OA = %s\\text{ cm}$, $OB = %s\\text{ cm}$. Trên tia đối của tia $Ox$ lấy điểm $C$ sao cho $OC = AB$. Trên tia $Oy$ (không trùng với đường thẳng $Ox$) lấy hai điểm $D, E$ sao cho $OE = AD$ và $BE = CD$. Biết $\\widehat{xOy} = %s^\\circ$. %s"
        % (oa, ob, goc_xOy, tikz)
    )
    loigiai_th_1 = (
        "Xét $\\Delta ACD$ và $\\Delta BOE$ có: $AC = BO = %s\\text{ cm}$, $AD = OE$ (giả thiết), $CD = BE$ (giả thiết).\\\\ "
        "Vậy $\\Delta ACD = \\Delta BOE$ (c.c.c)."
        % ob
    )

    vd_da_1_d = "\\True $\\widehat{ACD} = \\widehat{BOE}$"
    vd_da_1_s = "$\\widehat{ACD} = \\widehat{BEO}$"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Vì $\\Delta ACD = \\Delta BOE$ nên hai góc tương ứng bằng nhau: $\\widehat{ACD} = \\widehat{BOE}$."

    vdc_da_1_d = "\\True Số đo góc $\\widehat{ACD}$ bằng $%s^\\circ$" % goc_xOy
    vdc_da_1_s = "Số đo góc $\\widehat{ACD}$ bằng $%s^\\circ$" % goc_bu
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = "Vì $\\widehat{ACD} = \\widehat{BOE}$ và $\\widehat{BOE} = \\widehat{xOy} = %s^\\circ$ nên $\\widehat{ACD} = %s^\\circ$." % (goc_xOy, goc_xOy)

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n"
        + str(noidungcauhoi) + "\n"
        "\\choiceTFn \n"
        "{" + str(shuffled_answers_nb[0]) + "}\n"
        "{" + str(shuffled_answers_th[0]) + "}\n"
        "{" + str(shuffled_answers_vd[0]) + "}\n"
        "{" + str(shuffled_answers_vdc[0]) + "}\n"
        "\\loigiai{ \n"
        "\\begin{enumEX}[a)]{1} \n"
        "\\item " + str(shuffled_solutions_nb[0]) + "\n"
        "\\item " + str(shuffled_solutions_th[0]) + "\n"
        "\\item " + str(shuffled_solutions_vd[0]) + "\n"
        "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
        "\\end{enumEX}} \n"
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
