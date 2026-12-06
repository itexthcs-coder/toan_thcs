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

def bt_dang20_p2_b3_c3_hh7(self):
    # Dạng 20: Kỹ thuật lắp đặt hệ thống ống nước và giá đỡ (Ứng dụng thực tế 5)
    g_tu = random.choice([120, 125, 130, 135, 140])
    g_nhon = 180 - g_tu

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O1L) at (0,2.6);\n'
        '\\coordinate (O1R) at (6.2,2.6);\n'
        '\\coordinate (O2L) at (0,1.2);\n'
        '\\coordinate (O2R) at (6.2,1.2);\n'
        '\\coordinate (MD1) at (0,0);\n'
        '\\coordinate (MD2) at (6.2,0);\n'
        '\\coordinate (A) at (2.2,2.6);\n'
        '\\coordinate (B) at (3.6,1.2);\n'
        '\\draw[line width=1pt] (O1L)--(O1R) node[right] {Ống trên};\n'
        '\\draw[line width=1pt] (O2L)--(O2R) node[right] {Ống dưới};\n'
        '\\draw[line width=1pt] (MD1)--(MD2) node[right] {Mặt đất};\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\draw[line width=1pt] (1.2,3.0)--(1.2,0);\n'
        '\\draw[line width=1pt] (1.2,0.25)--(1.45,0.25)--(1.45,0);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\node at (1.8,2.35) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % g_tu

    noidungcauhoi = (
        'Một người thợ lắp đặt hai đường ống dẫn nước chính chạy dọc theo tường nhà sao cho cả hai đường ống đều song song với mặt đất nằm ngang. Để nối hai đường ống này, người thợ dùng một đoạn ống nối chéo $AB$ tạo với đường ống phía trên một góc tù bằng $%s^\\circ$ (như hình vẽ). Ngoài ra, người thợ đóng một thanh nẹp thẳng đứng vuông góc với mặt đất để cố định cả hai đường ống. Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (g_tu, tikz)
    )

    list_nb_da_1 = [
        '\\True Hai đường ống dẫn nước chính song song với nhau',
        'Hai đường ống dẫn nước chính cắt nhau tại một điểm'
    ]
    loigiai_nb_1 = (
        'Hai đường ống dẫn nước chính phân biệt cùng song song với mặt đất nằm ngang nên chúng song song với nhau.'
    )

    list_th_da_1 = [
        '\\True Thanh nẹp thẳng đứng vuông góc với cả hai đường ống dẫn nước chính',
        'Thanh nẹp thẳng đứng chỉ vuông góc với đường ống phía dưới mà không vuông góc với đường ống phía trên'
    ]
    loigiai_th_1 = (
        'Vì cả hai đường ống đều song song với mặt đất, mà thanh nẹp vuông góc với mặt đất nên thanh nẹp vuông góc với cả hai đường ống dẫn nước chính.'
    )

    list_vd_da_1 = [
        '\\True Góc nhọn tạo bởi đoạn ống nối chéo $AB$ và đường ống phía dưới có số đo bằng $%s^\\circ$' % g_nhon,
        'Góc nhọn tạo bởi đoạn ống nối chéo $AB$ và đường ống phía dưới có số đo bằng $%s^\\circ$' % g_tu
    ]
    loigiai_vd_1 = (
        'Vì hai đường ống song song với nhau nên góc tù tạo bởi $AB$ và đường ống phía dưới bằng góc tù tại $A$ (hai góc so le trong) và bằng $%s^\\circ$. Góc nhọn kề bù với góc tù đó có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$.'
        % (g_tu, g_tu, g_nhon)
    )

    list_vdc_da_1 = [
        '\\True Nếu người thợ lắp thêm một đường ống thẳng đi qua van khóa $A$ trên đường ống trên và song song với mặt đất thì đường ống này trùng với đường ống phía trên',
        'Nếu người thợ lắp thêm một đường ống thẳng đi qua van khóa $A$ trên đường ống trên và song song với mặt đất thì đường ống này sẽ cắt đường ống phía dưới'
    ]
    loigiai_vdc_1 = (
        'Theo tiên đề Euclid, qua điểm $A$ nằm ngoài đường thẳng chứa mặt đất chỉ có duy nhất một đường thẳng song song với mặt đất, đó chính là đường ống phía trên. Do đó đường ống lắp thêm đi qua $A$ và song song với mặt đất phải trùng với đường ống phía trên.'
    )

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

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

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
