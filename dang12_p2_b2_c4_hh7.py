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

def bt_dang12_p2_b2_c4_hh7(self):
    # Dạng 12: Vẽ tam giác bằng thước và compa từ 3 cạnh cho trước
    bc = random.choice([8, 9, 10])
    ab = random.randint(5, 7)
    ac = random.randint(6, 8)
    r1_sai = 3
    r2_sai = 4

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4,0);\n"
        "\\coordinate (A) at (1.5,1.8);\n"
        "\\coordinate (A1) at (1.5,-1.8);\n"
        "\\draw[line width=1pt] (B)--(C) (B)--(A)--(C) (B)--(A1)--(C);\n"
        "\\draw[line width=1pt, dashed] (1.0,2.1) arc (65:-65:2.3);\n"
        "\\draw[line width=1pt, dashed] (2.0,2.1) arc (125:235:2.5);\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (A1) circle (1pt) node[below] {$A'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Để vẽ tam giác $ABC$ có $BC = %s\\text{ cm}$, $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ bằng thước thẳng và compa, bạn Nam vẽ đoạn thẳng $BC = %s\\text{ cm}$, sau đó vẽ cung tròn tâm $B$ bán kính $%s\\text{ cm}$ và cung tròn tâm $C$ bán kính $%s\\text{ cm}$; hai cung tròn cắt nhau tại hai điểm phân biệt $A$ và $A'$. %s"
        % (bc, ab, ac, bc, ab, ac, tikz)
    )

    nb_da_1_d = "\\True Hai tam giác $ABC$ và $A'BC$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    nb_da_1_s = "Hai tam giác $ABC$ và $A'CB$ bằng nhau theo trường hợp cạnh - cạnh - cạnh"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Theo cách vẽ ta có $AB = A'B = %s\\text{ cm}$, $AC = A'C = %s\\text{ cm}$ và $BC$ là cạnh chung.\\\\ "
        "Vậy $\\Delta ABC = \\Delta A'BC$ (c.c.c)."
        % (ab, ac)
    )

    th_da_1_d = "\\True Tia $BC$ là tia phân giác của góc $ABA'$"
    th_da_1_s = "Tia $AB$ là tia phân giác của góc $CBC'$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = "Vì $\\Delta ABC = \\Delta A'BC$ nên $\\widehat{ABC} = \\widehat{A'BC}$. Mặt khác tia $BC$ nằm giữa hai tia $BA$ và $BA'$ nên $BC$ là tia phân giác của góc $ABA'$."

    vd_da_1_d = "\\True Hai góc $\\widehat{BAC}$ và $\\widehat{BA'C}$ có số đo bằng nhau"
    vd_da_1_s = "Tổng số đo hai góc $\\widehat{BAC} + \\widehat{BA'C}$ luôn bằng $180^\\circ$"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Vì $\\Delta ABC = \\Delta A'BC$ nên $\\widehat{BAC} = \\widehat{BA'C}$ (hai góc tương ứng)."

    vdc_da_1_d = "\\True Nếu giữ nguyên $BC = %s\\text{ cm}$ nhưng đổi bán kính hai cung tròn thành $%s\\text{ cm}$ và $%s\\text{ cm}$ thì không vẽ được tam giác" % (bc, r1_sai, r2_sai)
    vdc_da_1_s = "Nếu giữ nguyên $BC = %s\\text{ cm}$ nhưng đổi bán kính hai cung tròn thành $%s\\text{ cm}$ và $%s\\text{ cm}$ thì vẫn vẽ được hai tam giác bằng nhau" % (bc, r1_sai, r2_sai)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = "Vì $%s + %s = %s < %s$ nên hai cung tròn không cắt nhau, do đó không tồn tại điểm $A$ để tạo thành tam giác." % (r1_sai, r2_sai, r1_sai + r2_sai, bc)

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
