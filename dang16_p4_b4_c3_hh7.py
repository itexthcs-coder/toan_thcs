# -*- coding: utf-8 -*-
"""
Created on Sun Dec 06 15:33:00 2026
@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def bt_dang16_p4_b4_c3_hh7(self):
    # Dạng 16 (Thực tế): Thiết kế thanh giằng ngang trên thang chữ A
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_chan = random.choice([65, 68, 70, 72, 75])
        goc_BMN = 180 - goc_chan
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (2.2, 3.5);\n"
            "\\coordinate (B) at (0.8, 0.5);\n"
            "\\coordinate (C) at (3.6, 0.5);\n"
            "\\coordinate (M) at ($(A)!0.55!(B)$);\n"
            "\\coordinate (N) at ($(A)!0.55!(C)$);\n"
            "\\draw[line width=1pt] (0, 0.5)--(4.4, 0.5);\n"
            "\\draw[line width=1pt] (B)--(A)--(C);\n"
            "\\draw[line width=1pt] (M)--(N);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Một chiếc thang chữ $A$ khi mở ra đặt trên mặt đất phẳng thì hai chân thang $AB$ và $AC$ tạo với mặt đất $BC$ các góc bằng nhau là $\\widehat{ABC} = \\widehat{ACB} = %s^\\circ$. Để cố định thang cho an toàn, người thợ lắp thêm một thanh giằng ngang $MN$ nối hai chân thang ($M$ thuộc $AB$, $N$ thuộc $AC$) sao cho góc tạo bởi thanh giằng và chân thang phía trên là $\\widehat{AMN} = %s^\\circ$ (như hình vẽ).\\\\
            a) Chứng minh rằng thanh giằng $MN$ song song với mặt đất $BC$.\\\\
            b) Tính số đo $\\widehat{BMN}$ và $\\widehat{MNC}$.%s'''
            % (goc_chan, goc_chan, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét hai đường thẳng $MN$ và $BC$ bị cắt bởi đường thẳng $AB$, ta thấy:\\\\
            $\\widehat{AMN} = %s^\\circ$ và $\\widehat{ABC} = %s^\\circ$ nên $\\widehat{AMN} = \\widehat{ABC}$.\\\\
            Mà hai góc này nằm ở vị trí đồng vị. Theo dấu hiệu nhận biết hai đường thẳng song song, suy ra $MN // BC$ (thanh giằng song song với mặt đất).
            \\item Vì $\\widehat{AMN}$ và $\\widehat{BMN}$ là hai góc kề bù nên:\\\\
            $\\widehat{BMN} = 180^\\circ - \\widehat{AMN} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Mặt khác, vì $MN // BC$ nên đường thẳng $AC$ cắt hai đường thẳng song song $MN$ và $BC$ tạo thành cặp góc đồng vị bằng nhau: $\\widehat{ANM} = \\widehat{ACB} = %s^\\circ$.\\\\
            Vì $\\widehat{ANM}$ và $\\widehat{MNC}$ là hai góc kề bù nên:\\\\
            $\\widehat{MNC} = 180^\\circ - \\widehat{ANM} = 180^\\circ - %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (goc_chan, goc_chan, goc_chan, goc_BMN, goc_chan, goc_chan, goc_BMN)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang16_p4_b4_c3_hh7(None))
